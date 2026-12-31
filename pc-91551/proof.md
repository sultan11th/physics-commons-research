# The closest frequency pairs are optimal: full proof

## 0. Statement

Let $`\omega_1,\dots,\omega_N`$ be independent and uniform on $`[0,1]`$. Write $`\sigma_j^-=|g\rangle_j\langle e|`$, $`\sigma_j^+=(\sigma_j^-)^\dagger`$, $`n_j=\sigma_j^+\sigma_j^-`$, $`S^\pm=\sum_j\sigma_j^\pm`$, $`D=\sum_j\omega_jn_j`$ and

```math
H=D-\frac iN S^+S^- .
```

$`\Gamma_{N,k}`$ is the minimum of $`-\mathrm{Im}\,z`$ over the spectrum of $`H`$ on the sector $`\sum_jn_j=k`$. Let $`d_{(1)}\le\dots\le d_{(N-1)}`$ be the sorted internal gaps between consecutive detunings, and

```math
A_{N,K}=\frac N8\sum_{a=1}^K d_{(a)}^2 .
```

**Theorem 1.** Fix $`\kappa\lt 4/7`$. For every deterministic sequence $`k=k(N)`$ with $`1\le k\le N^\kappa`$,

```math
\Gamma_{N,k}/A_{N,k}\to1\quad\text{in probability.}
```

If also $`k\to\infty`$, then $`N^3\Gamma_{N,k}/k^3\to1/24`$ in probability.

**Corollary (the question).** For $`k=\lfloor\sqrt N\rfloor`$ we have $`N^{3/2}\Gamma_{N,k}\to1/24`$ in probability.

The corollary follows from Theorem 1 with $`\kappa=1/2`$, since $`k^3/N^{3/2}\to1`$.

**Theorem 2 (upper half, wider range).** For fixed $`\kappa\lt 1`$, every sequence $`1\le k\le N^\kappa`$ and every $`\epsilon\gt 0`$, $`\Pr\{\Gamma_{N,k}\gt (1+\epsilon)A_{N,k}\}\to0`$.

What is new. The proposers of the problem proved Theorem 2 for $`k\le\sqrt N`$ and Theorem 1 for $`k\le N^{1/7}/\log N`$ (reference [P] at the end). Section 5 follows their construction for the upper half and is included so that this text is complete. The lower half (Sections 2 to 4) is new and uses a different method.

Conventions. $`L=\log N`$ (natural). All statements are for $`N`$ large enough, depending only on $`\kappa`$. "With high probability" means with probability tending to one. The detunings are distinct with probability one. Norms of operators are operator norms, and inner products are conjugate linear in the first slot. For an operator $`X`$ and a vector $`\psi`$, $`\langle X\rangle=\langle\psi,X\psi\rangle`$. We write $`\omega_{ij}=\omega_i-\omega_j`$.

## 1. Gaps

**Lemma 1.** Fix $`\kappa\lt 1`$ and let $`1\le k\le N^\kappa`$.
(a) $`d_{(k)}\le Lk/N^2`$ with probability at least $`1-4/L-o(1)`$.
(b) If $`k\to\infty`$, then $`N^3A_{N,k}/k^3\to1/24`$ in probability.
(c) If $`k'=k'(N)`$ is a deterministic sequence of integers with $`|k'-k|\le\delta_Nk`$ and $`\delta_N\to0`$, then $`A_{N,k'}/A_{N,k}\to1`$ in probability.

*Proof.* The $`N+1`$ spacings, end gaps included, have the law of $`N+1`$ independent exponentials of mean one divided by their sum $`T`$, and $`T/N\to1`$ in probability. The $`a`$-th smallest of the $`N-1`$ internal exponentials has, jointly in $`a`$, the representation $`U_{(a)}=\sum_{j=1}^aX_j/(N-j)`$ with $`X_j`$ independent exponentials of mean one (the minimum of $`N-1`$ exponentials has rate $`N-1`$, and by the memoryless property the argument restarts with one variable less). So $`d_{(a)}=U_{(a)}/T`$.

(a) $`\mathbb E\,U_{(k)}\le k/(N-k)\le2k/N`$. By Markov, $`U_{(k)}\le Lk/(2N)`$ with probability at least $`1-4/L`$. Also $`T\ge N/2`$ with high probability.

(b) For $`a\le k\le N^\kappa`$ all denominators are $`N(1+o(1))`$ uniformly. Hence $`N^3A_{N,k}/k^3=\frac18(N/T)^2(1+o(1))\,k^{-3}\sum_{a\le k}(X_1+\dots+X_a)^2`$. For an infinite independent sequence, $`(X_1+\dots+X_a)/a\to1`$ almost surely, so $`k^{-3}\sum_{a\le k}(X_1+\dots+X_a)^2\to1/3`$ almost surely. The representation is used separately for each $`N`$, and the variables for different $`N`$ need not be related. This does no harm. For each $`N`$ the vector $`(X_1,\dots,X_k)`$ has the law of the first $`k`$ terms of that one infinite sequence, and convergence in probability to a constant depends only on the law for each $`N`$. So $`k^{-3}\sum_{a\le k}(X_1+\dots+X_a)^2\to1/3`$ in probability, also when the $`X_j`$ change with $`N`$. The same holds for $`T/N\to1`$, and the product of the factors tends to $`1/24`$ in probability.

(c) It is enough to show that every subsequence has a further subsequence with the claimed limit. Pass to one along which $`k`$ is constant or tends to infinity. If $`k`$ is constant, then $`k'=k`$ for large $`N`$. If $`k\to\infty`$, use (b) for $`k`$ and $`k'`$. $`\square`$

## 2. Exact identities

Everything in this section holds for every $`N\ge2`$ and all distinct real $`\omega_j`$.

Let $`P_{ij}`$ be the swap of sites $`i`$ and $`j`$. On two sites it is $`+1`$ on $`|gg\rangle`$, $`|ee\rangle`$, $`T_{ij}=(|eg\rangle+|ge\rangle)/\sqrt2`$ and $`-1`$ on the singlet $`S_{ij}=(|eg\rangle-|ge\rangle)/\sqrt2`$. So $`P_{ij}-1=-2P_S^{ij}`$, where $`P_S^{ij}`$ projects sites $`i,j`$ on the singlet. In spin operators,

```math
P_{ij}-1=\sigma_i^+\sigma_j^-+\sigma_j^+\sigma_i^-+2n_in_j-n_i-n_j. \tag{1}
```

Both sides vanish on $`gg`$ and $`ee`$, exchange $`eg`$ and $`ge`$ with coefficient 1, and have diagonal entry $`-1`$ there.

**Lemma 2 (charges).** Put

```math
R_j=n_j-\frac iN\sum_{i\ne j}\frac{P_{ij}-1}{\omega_j-\omega_i}.
```

Then (i) $`[R_j,R_l]=0`$ for all $`j,l`$. (ii) $`\sum_j\omega_jR_j=H-\frac iN\,k(k-1-N)`$ on the sector with $`k`$ excitations, so $`[R_j,H]=0`$. (iii) $`[S^-,R_j]=\sigma_j^-`$.

*Proof.* (i) Let $`j\ne l`$ and $`c=-i/N`$. The part of $`[R_j,R_l]`$ linear in $`c`$ is $`\frac{[n_j,P_{jl}]}{\omega_l-\omega_j}+\frac{[P_{jl},n_l]}{\omega_j-\omega_l}=\frac{[n_j+n_l,P_{jl}]}{\omega_l-\omega_j}=0`$. All other linear terms vanish because $`[n_j,P_{il}]=0`$ for $`i\neq j`$ and $`l\ne j`$. In the quadratic part, swaps of disjoint pairs commute. What is left is, for each third site $`i`$,

```math
\frac{[P_{ij},P_{il}]}{(\omega_j-\omega_i)(\omega_l-\omega_i)}+\frac{[P_{ij},P_{jl}]}{(\omega_j-\omega_i)(\omega_l-\omega_j)}+\frac{[P_{jl},P_{il}]}{(\omega_j-\omega_l)(\omega_l-\omega_i)} .
```

The product $`C=P_{ij}P_{jl}=P_{jl}P_{il}=P_{il}P_{ij}`$ is a three-cycle, with inverse equal to each of the reversed products. So the three commutators are $`-(C-C^{-1})`$, $`C-C^{-1}`$ and $`C-C^{-1}`$. Multiplying the sum by $`(\omega_j-\omega_i)(\omega_l-\omega_i)(\omega_l-\omega_j)`$ gives $`(C-C^{-1})\,[-(\omega_l-\omega_j)+(\omega_l-\omega_i)-(\omega_j-\omega_i)]=0`$.

(ii) The coefficients combine to $`\sum_j\omega_jR_j=D-\frac iN\sum_{i\lt j}(P_{ij}-1)`$. By (1), $`\sum_{i\lt j}(P_{ij}-1)=S^+S^--k+k(k-1)-(N-1)k=S^+S^-+k(k-1-N)`$ on the sector. $`H`$ preserves the sectors, so it commutes with each $`R_j`$ by (i).

(iii) $`S^-`$ commutes with every swap, and $`[S^-,n_j]=[\sigma_j^-,n_j]=\sigma_j^-`$. $`\square`$

**The eigenvector.** Let $`z`$ be an eigenvalue of $`H`$ on the $`k`$ sector. Its eigenspace is invariant under the commuting operators $`R_j`$, so it contains a unit vector $`\psi`$ with

```math
H\psi=z\psi,\qquad R_j\psi=r_j\psi\quad(1\le j\le N).
```

Put $`\Gamma=-\mathrm{Im}\,z`$, $`b=S^-\psi`$ and $`\beta=\|b\|`$. The imaginary part of $`\langle\psi,H\psi\rangle`$ gives

```math
\beta^2=N\Gamma. \tag{2}
```

For a set $`C`$ of sites put $`\Phi_C=\sum_{j\in C}\sigma_j^-\psi`$, $`R_C=\sum_{j\in C}R_j`$, $`r_C=\sum_{j\in C}r_j`$, $`n_C=\sum_{j\in C}n_j`$. Lemma 2 (iii) gives

```math
\Phi_C=S^-R_C\psi-R_CS^-\psi=(r_C-R_C)\,b. \tag{3}
```

In $`R_C`$ the terms with both sites in $`C`$ cancel, since $`P_{ij}`$ is symmetric and $`1/(\omega_j-\omega_i)`$ is antisymmetric:

```math
R_C=n_C-\frac iN\sum_{j\in C}\sum_{i\notin C}\frac{P_{ij}-1}{\omega_j-\omega_i}. \tag{4}
```

**Lemma 3 (balance).** Let $`X`$ be an operator with $`[X,D]=Y`$. Then

```math
\langle Y\rangle+2i\Gamma\langle X\rangle=\frac iN\Big(2\langle b,Xb\rangle+\langle [X,S^+]^\dagger\psi,b\rangle+\langle b,[S^-,X]\psi\rangle\Big).
```

In particular, if $`Y=\delta X`$ with $`\delta`$ real and nonzero, then

```math
|\langle X\rangle|\le\frac1{N|\delta|}\Big(2|\langle b,Xb\rangle|+|\langle [X,S^+]^\dagger\psi,b\rangle|+|\langle b,[S^-,X]\psi\rangle|\Big).
```

*Proof.* $`\langle\psi,(XH-H^\dagger X)\psi\rangle=(z-\bar z)\langle X\rangle=-2i\Gamma\langle X\rangle`$. On the other side, $`XH-H^\dagger X=Y-\frac iN(XS^+S^-+S^+S^-X)`$, with $`XS^+S^-=S^+XS^-+[X,S^+]S^-`$ and $`S^+S^-X=S^+XS^-+S^+[S^-,X]`$. This proves the identity. The bound follows from $`|\delta+2i\Gamma|\ge|\delta|`$. $`\square`$

We use it for the following operators. All sites named are distinct.

* $`X=\sigma_i^+\sigma_j^-`$. Then $`[X,D]=(\omega_j-\omega_i)X`$, $`[X,S^+]=\sigma_i^+(1-2n_j)`$ and $`[S^-,X]=(1-2n_i)\sigma_j^-`$. With $`y_{ij}=(1-2n_j)\sigma_i^-\psi`$,

```math
|\langle\sigma_i^+\sigma_j^-\rangle|\le\frac1{N|\omega_{ij}|}\Big(2|\langle\sigma_i^-b,\sigma_j^-b\rangle|+|\langle y_{ij},b\rangle|+|\langle b,y_{ji}\rangle|\Big). \tag{5}
```

* $`X=\sigma_i^+f\sigma_{l}^-`$ with $`f=(1-2n_j)(1-2n_{m})`$. Here $`\|X\|\le1`$ and $`[X,D]=(\omega_l-\omega_i)X`$, because $`f`$ commutes with $`D`$. The commutator with $`S^+`$ is a sum of three nonzero terms, from the sites $`j`$, $`m`$ and $`l`$, of norms at most $`2,2,1`$ (since $`[1-2n_j,\sigma_j^+]=-2\sigma_j^+`$). The same count holds for $`[S^-,X]`$. So

```math
|\langle X\rangle|\le\frac{2\beta^2+10\beta}{N|\omega_{il}|}. \tag{6}
```

* $`X=\sigma_i^+(1-n_j)(1-n_m)\sigma_l^-`$. The same count with norms $`1,1,1`$ gives

```math
|\langle X\rangle|\le\frac{2\beta^2+6\beta}{N|\omega_{il}|}. \tag{7}
```

**Lemma 4 (singlet identity).** Let $`a=\{1,2\}`$ be two sites, $`\delta=\omega_1-\omega_2`$. Let $`P_S,P_{T_0},P_{ee},P_{gg}`$ project these two sites on $`S`$, $`T=T_{12}`$, $`|ee\rangle`$, $`|gg\rangle`$ and put $`p_S=\langle P_S\rangle`$, $`p_{T_0}=\langle P_{T_0}\rangle`$. Let $`O=|T\rangle\langle S|`$, $`\chi=|gg\rangle\langle S|\psi`$, $`\xi=|S\rangle\langle ee|\psi`$ (identity on the other sites). Then

```math
\frac\delta2(p_{T_0}-p_S)+2i\Gamma\langle O\rangle=\frac iN\Big(2\langle b,Ob\rangle+\sqrt2\langle b,\chi\rangle-\sqrt2\langle\xi,b\rangle\Big).
```

*Proof.* On the pair, $`\omega_1n_1+\omega_2n_2=\frac{\omega_1+\omega_2}2(n_1+n_2)+\frac\delta2(n_1-n_2)`$. The operator $`n_1-n_2`$ exchanges $`S`$ and $`T`$, and $`O`$ commutes with $`n_1+n_2`$. So $`[O,D]=\frac\delta2(|T\rangle\langle T|-|S\rangle\langle S|)`$. Let $`s^\pm=\sigma_1^\pm+\sigma_2^\pm`$. Then $`s^\pm S=0`$, $`s^+T=\sqrt2\,|ee\rangle`$ and $`s^-T=\sqrt2\,|gg\rangle`$. Hence $`[O,S^+]=-s^+O=-\sqrt2|ee\rangle\langle S|`$ and $`[S^-,O]=s^-O=\sqrt2|gg\rangle\langle S|`$. Insert these in Lemma 3. $`\square`$

We also note, for a pair $`a=\{1,2\}`$,

```math
\chi=\tfrac1{\sqrt2}\big((1-n_2)\sigma_1^--(1-n_1)\sigma_2^-\big)\psi,\qquad \|\Phi_a\|^2=2p_{T_0}+2p_{ee},\qquad \langle n_a\rangle=p_S+p_{T_0}+2p_{ee}\le p_S+\|\Phi_a\|^2. \tag{8}
```

## 3. Bounds for a partition into small clusters

Let $`\mathcal C`$ be a partition of the sites into sets of at most $`m`$ elements. Write $`C(j)`$ for the set containing $`j`$ and

```math
\Lambda\ \ge\ \max_j\sum_{i\notin C(j)}\frac1{N|\omega_{ij}|},\qquad \Lambda\ge1 .
```

Let $`\mathcal K`$ be the symmetric matrix with entries $`1/(N|\omega_{ij}|)`$ for $`i\notin C(j)`$ and zero otherwise. Its row sums, and so its norm on $`\ell^2`$, are at most $`\Lambda`$. Put $`u_i=\langle n_i\rangle`$ and $`v_i=\|n_ib\|=\|\sigma_i^-b\|`$. Since $`b`$ has $`k-1`$ excitations,

```math
\sum_iu_i=k,\qquad\sum_iv_i^2=(k-1)\beta^2\le k\beta^2 . \tag{9}
```

The projection $`Q_{ij}=1-(1-n_i)(1-n_j)=n_i+(1-n_i)n_j`$ commutes with $`P_{ij}`$, and $`(P_{ij}-1)(1-Q_{ij})=0`$. So for every vector $`\phi`$

```math
\|(P_{ij}-1)\phi\|\le2\|Q_{ij}\phi\|\le2(\|n_i\phi\|+\|n_j\phi\|),\qquad |\langle P_{ij}-1\rangle|\le2\langle Q_{ij}\rangle\le2(u_i+u_j). \tag{10}
```

**Lemma 5 (what is not hidden inside clusters).** $`\sum_{C}\|\Phi_C\|^2\le4m(1+4\Lambda)^2k\beta^2`$.

*Proof.* By (4) and (10), $`|r_C|=|\langle R_C\rangle|\le\sum_{j\in C}\rho_j`$ with $`\rho_j=u_j(1+2\Lambda)+2(\mathcal Ku)_j`$. Since $`u\le1`$, $`\rho_j\le1+4\Lambda`$. Also $`\sum_j\rho_j\le(1+4\Lambda)k`$. So $`\sum_C|r_C|^2\le m(1+4\Lambda)\cdot(1+4\Lambda)k`$. In the same way $`\|R_Cb\|\le\sum_{j\in C}\tau_j`$ with $`\tau=(1+2\Lambda)v+2\mathcal Kv`$. By Cauchy-Schwarz $`\sum_C\|R_Cb\|^2\le m\|\tau\|^2\le m(1+4\Lambda)^2k\beta^2`$. Now use (3) and $`\|x-y\|^2\le2\|x\|^2+2\|y\|^2`$. $`\square`$

**Lemma 6 (almost orthogonal families).** Assume $`\beta\le1`$.
(a) $`\sum|\langle y_{ij},b\rangle|^2\le(m^2+12m\beta\Lambda)\beta^2`$, where the sum is over ordered pairs $`(i,j)`$ of distinct sites in a common cluster.
(b) For any family of two-element clusters $`a`$ with vectors $`\chi_a`$ as in Lemma 4, $`\sum_a|\langle\chi_a,b\rangle|^2\le(1+8\beta\Lambda)\beta^2`$.

*Proof.* For vectors $`x_\alpha`$ with Gram matrix $`G`$, $`\sum_\alpha|\langle x_\alpha,b\rangle|^2\le\|G\|\,\|b\|^2`$, and $`\|G\|`$ is at most the largest absolute row sum. (a) Each entry is at most 1 in modulus. The row of $`(i,j)`$ has at most $`m(m-1)`$ entries from the same cluster. For $`(i',j')`$ in another cluster, $`\langle y_{ij},y_{i'j'}\rangle=\langle\sigma_i^+(1-2n_j)(1-2n_{j'})\sigma_{i'}^-\rangle`$, and (6) bounds it by $`12\beta/(N|\omega_{ii'}|)`$. Each $`i'`$ occurs with at most $`m-1`$ values of $`j'`$. (b) The diagonal entries are $`p_S\le1`$. For $`a\ne a'`$, (8) writes $`\langle\chi_a,\chi_{a'}\rangle`$ as $`\frac12`$ times a sum of four terms of the form (7), one for each $`i\in a`$, $`i'\in a'`$. The off-diagonal row sum is at most $`\frac12\sum_{i\in a}\sum_{i'\notin a}8\beta/(N|\omega_{ii'}|)\le8\beta\Lambda`$. $`\square`$

**Lemma 7 (dichotomy for a pair).** Let $`a=\{1,2\}`$ be a two-element cluster with $`d=|\omega_1-\omega_2|`$. Put $`P_T=1-P_S`$, and let $`r_1`$ be the eigenvalue of $`R_1`$. Then at least one of the following holds.

(S) $`\|P_T\psi\|\le3\Lambda Nd`$ and $`\|P_Tb\|\le(1+3\Lambda\beta)Nd`$.

(N) $`p_S\le(Nd)^2\|E_a\psi\|^2`$, where $`E_a=R_1-\alpha P_S`$ and $`\alpha=\frac{2i}{N(\omega_1-\omega_2)}`$.

Moreover, over any family of two-element clusters with $`d\le d_*`$, the total of $`p_S`$ over the pairs satisfying (N) is at most $`(Nd_*)^2(1+4\Lambda)^2k`$.

*Proof.* From $`P_{12}-1=-2P_S`$ we get $`R_1=\alpha P_S+E_a`$ with $`E_a=n_1-\frac iN\sum_{i\notin a}\frac{P_{1i}-1}{\omega_1-\omega_i}`$ and $`\|E_a\|\le1+2\Lambda\le3\Lambda`$. Also $`|\alpha|=2/(Nd)`$. Either $`|r_1|\ge|\alpha|/2`$ or $`|\alpha-r_1|\ge|\alpha|/2`$.

First case. Apply $`P_T`$ to $`R_1\psi=r_1\psi`$. This gives $`r_1P_T\psi=P_TE_a\psi`$, so $`\|P_T\psi\|\le2\|E_a\|/|\alpha|\le3\Lambda Nd`$. Apply $`P_T`$ to $`(r_1-R_1)b=\sigma_1^-\psi`$, which is (3) for $`C=\{1\}`$. This gives $`r_1P_Tb=P_TE_ab+P_T\sigma_1^-\psi`$, so $`\|P_Tb\|\le(3\Lambda\beta+1)Nd`$. This is (S).

Second case. Apply $`P_S`$ to $`R_1\psi=r_1\psi`$. This gives $`(r_1-\alpha)P_S\psi=P_SE_a\psi`$, so $`p_S\le4\|E_a\psi\|^2/|\alpha|^2`$. This is (N).

For the total, (10) gives $`\|E_a\psi\|\le(1+2\Lambda)q_1+2(\mathcal Kq)_1`$ with $`q_i=\sqrt{u_i}=\|n_i\psi\|`$. The first sites of different pairs are different, so $`\sum_a\|E_a\psi\|^2\le(1+4\Lambda)^2\sum_iq_i^2=(1+4\Lambda)^2k`$. $`\square`$

**Lemma 8 (each singlet pair costs its share).** Let $`a`$ satisfy (S) and let $`\beta\le1`$. Then

```math
|\langle\chi_a,b\rangle|\ge\frac{Nd}{2\sqrt2}\Big(1-2(3\Lambda Nd)^2-24\Lambda\beta-4\beta\Big)-\frac{Nd}{2\sqrt2}\,12\Lambda\beta^2 .
```

*Proof.* Put $`\epsilon=3\Lambda Nd`$. In Lemma 4 take absolute values:

```math
\sqrt2|\langle b,\chi_a\rangle|\ge\frac{Nd}2(p_S-p_{T_0})-2N\Gamma|\langle O\rangle|-2|\langle b,Ob\rangle|-\sqrt2|\langle\xi,b\rangle| .
```

Here $`p_S-p_{T_0}\ge1-2\|P_T\psi\|^2\ge1-2\epsilon^2`$. By (2), $`2N\Gamma|\langle O\rangle|\le2\beta^2\|P_T\psi\|\le6\Lambda\beta^2Nd`$. Next $`2|\langle b,Ob\rangle|\le2\|P_Tb\|\,\beta\le2\beta(1+3\Lambda\beta)Nd\le(2\beta+6\Lambda\beta)Nd`$, where $`\beta\le1`$ was used. Finally $`\sqrt2|\langle\xi,b\rangle|\le\sqrt2\,\|P_T\psi\|\beta\le3\sqrt2\Lambda\beta Nd\le6\Lambda\beta Nd`$. The sum of the error terms is at most $`\frac{Nd}2(2\epsilon^2+12\Lambda\beta^2+4\beta+24\Lambda\beta)`$. $`\square`$

All errors in Lemma 8 are relative to $`Nd`$. This is the point that makes the constant sharp for every pair, also for the closest ones.

## 4. Lower bound

It is enough to prove Theorem 1 for $`\kappa`$ close to $`4/7`$. Write $`\kappa=4/7-\theta`$ with $`0\lt \theta\le1/14`$. So $`k\le N^{4/7-\theta}`$, and the case $`\theta=1/14`$ is $`k\le\sqrt N`$. Set

```math
s=N^{-8/7},\qquad g=k\,N^{-13/7-\theta},\qquad d_*=N^{-8/7-\theta},\qquad \Lambda=7LN^{1/7}.
```

Then $`g\le N^{-9/7-2\theta}\lt s`$ and $`d_*\lt s`$. Clusters are the maximal runs of consecutive detunings in which neighbours have distance at most $`s`$.

**Lemma 9 (good event).** With high probability all of the following hold.
(E1) Every half-open interval of length $`1/N`$ contains at most $`3L`$ detunings.
(E2) Every cluster has at most 8 points.
(E3) At most $`kN^{-\theta/2}`$ clusters have at least 3 points and two points at distance less than $`g`$.
(E4) For $`t=g`$ and $`t=d_*`$, $`\ \sum_{i\ne j,\ |\omega_{ij}|\ge t}(N|\omega_{ij}|)^{-2}\le2L/t`$.
(E5) $`d_{(k)}\le Lk/N^2`$.
On (E1), for $`N`$ large, $`\sum_{i\notin C(j)}1/(N|\omega_{ij}|)\le\Lambda`$ for all $`j`$.

*Proof.* (E1) Divide $`[0,1]`$ into $`N`$ cells of length $`1/N`$. A given cell contains at least $`q=\lceil L\rceil`$ points with probability at most $`\binom NqN^{-q}\le1/q!\le(e/q)^q\le(e/L)^L`$. The union over cells costs at most $`N(e/L)^L=e^{L(2-\log L)}\to0`$. With probability one no detuning is an endpoint of a cell. Apart from such endpoints, a half-open interval of length $`1/N`$ meets at most two cells, and each holds at most $`q-1\le L`$ points. So it contains at most $`2L\le3L`$ detunings.

(E2) A cluster of at least 9 points contains 9 points in an interval of length $`8s`$. The expected number of such 9-subsets is at most $`N^9(16s)^8=16^8N^{-1/7}\to0`$.

(E3) If a cluster has at least 3 points and two of them at distance less than $`g`$, then two consecutive points $`x,y`$ of it have distance less than $`g`$, and one of them, call it $`x`$, has a further neighbour $`z`$ of the cluster at distance at most $`s`$. The expected number of such ordered triples is at most $`N^3\cdot2g\cdot2s=4kN^{3-13/7-\theta-8/7}=4kN^{-\theta}`$. By Markov the number exceeds $`kN^{-\theta/2}`$ with probability at most $`4N^{-\theta/2}`$.

(E4) The expectation is at most $`N^2\cdot N^{-2}\cdot2\int_t^\infty x^{-2}dx=2/t`$. Use Markov with the factor $`L`$.

(E5) is Lemma 1 (a).

For the last statement, points outside $`C(j)`$ have distance more than $`s`$ from $`\omega_j`$. Those within $`1/N`$ number at most $`6L`$ and contribute at most $`6L/(Ns)=6LN^{1/7}`$. Those at distance between $`q/N`$ and $`(q+1)/N`$ contribute at most $`6L/q`$, for $`1\le q\le N`$. The sum of these is at most $`6L(1+\log N)`$, which is at most $`LN^{1/7}`$ for $`N`$ large (this needs $`N`$ of order $`10^{17}`$, so the constants are asymptotic ones). $`\square`$

**Assumption for the rest of the section.** Work on the good event. If $`\Gamma_{N,k}\ge A_{N,k}`$ there is nothing to prove. So assume $`\Gamma_{N,k}\lt A_{N,k}`$, and let $`\psi`$ be the joint eigenvector of Section 2 for an eigenvalue of width $`\Gamma=\Gamma_{N,k}`$. By (2) and (E5),

```math
\beta^2=N\Gamma\le\frac{N^2}8\,k\,\frac{L^2k^2}{N^4}\quad\Longrightarrow\quad\beta\le\frac{Lk^{3/2}}N\le LN^{-1/7-3\theta/2},\qquad \Lambda\beta\le7L^2N^{-3\theta/2}. \tag{11}
```

So $`\beta\le1`$ and $`\Lambda\beta\to0`$. Lemmas 5 to 8 apply with $`m=8`$. In Lemma 6 (a) the factor $`m^2+12m\beta\Lambda`$ is at most $`65`$.

### 4.1 Almost all excitations sit in singlets on close pairs

Split $`k=\sum_C\langle n_C\rangle`$ into five classes of clusters. Recall

```math
\langle n_C\rangle=\|\Phi_C\|^2-\sum_{i\ne j\in C}\langle\sigma_i^+\sigma_j^-\rangle . \tag{12}
```

**All $`\|\Phi_C\|^2`$ together.** Lemma 5 gives at most $`32\cdot25\,(\Lambda\beta)^2k`$.

**Class I, one point.** Here $`\langle n_C\rangle=\|\Phi_C\|^2`$, already counted.

**Class II, at least 3 points and two at distance less than $`g`$.** By (E2) and (E3) they hold at most $`8kN^{-\theta/2}`$.

**Class III, at least 3 points, all distances at least $`g`$.** By (5), (12) and $`2v_iv_j\le v_i^2+v_j^2`$, the double sums in (12) add up to at most

```math
\frac{2}{Ng}\sum_{(i,j)}v_iv_j+2\Big(\sum_{(i,j)}\frac1{(N|\omega_{ij}|)^2}\Big)^{1/2}\Big(\sum_{(i,j)}|\langle y_{ij},b\rangle|^2\Big)^{1/2}
\le\frac{14k\beta^2}{Ng}+2\Big(\frac{2L}g\Big)^{1/2}(65)^{1/2}\beta .
```

The sums are over ordered pairs in common clusters of the class. Each site is in at most 7 pairs in each order, so $`\sum_{(i,j)} v_iv_j\le7\sum_i v_i^2\le7k\beta^2`$. The second part used (E4) and Lemma 6 (a). By (11),

```math
\frac{\beta^2}{Ng}\le L^2k^2N^{-8/7+\theta}\le L^2N^{-\theta},\qquad \frac{\beta}{k\sqrt g}\le LN^{-1/14+\theta/2}\le LN^{-\theta/2}.
```

The last step is $`\theta\le1/14`$.

**Class IV, exactly 2 points at distance at least $`d_*`$.** The same computation with $`d_*`$ in place of $`g`$ and one partner per site gives at most $`\frac{2k\beta^2}{Nd_*}+2(130L/d_*)^{1/2}\beta`$ for the double sums. By (11),

```math
\frac{\beta^2}{Nd_*}\le L^2N^{-1/7-2\theta},\qquad\frac{\beta}{k\sqrt{d_*}}\le L\,k^{1/2}N^{-3/7+\theta/2}\le LN^{-1/7}.
```

**Class V, exactly 2 points at distance less than $`d_*`$.** Here $`\Lambda Nd_*=7LN^{-\theta}`$, which tends to zero. Let $`\mathcal S`$ be the set of class V pairs that satisfy (S) of Lemma 7, and $`K=|\mathcal S|`$. By (8), $`\langle n_a\rangle\le p_S+\|\Phi_a\|^2`$. Pairs in $`\mathcal S`$ have $`p_S\le1`$. The other pairs satisfy (N), and by Lemma 7 their total $`p_S`$ is at most $`(Nd_*)^2(1+4\Lambda)^2k\le25(\Lambda Nd_*)^2k\le25\cdot49L^2N^{-2\theta}k`$.

**Sum.** Adding all classes, $`k\le K+k\cdot(\text{a fixed power of }L)\cdot N^{-\theta/2}`$, with a constant that depends on nothing. Hence for $`N`$ large

```math
K\ge(1-N^{-\theta/3})\,k. \tag{13}
```

### 4.2 The width

For $`a\in\mathcal S`$ let $`d_a`$ be the distance of its two points. Lemma 8 applies, since $`\beta\le1`$. By (11) and $`3\Lambda Nd_a\le21LN^{-\theta}`$, all its relative errors are at most a power of $`L`$ times $`N^{-3\theta/2}`$, or times $`N^{-2\theta}`$, or times $`N^{-1/7}`$. So $`|\langle\chi_a,b\rangle|\ge(1-N^{-\theta/3})\frac{Nd_a}{2\sqrt2}`$. With Lemma 6 (b),

```math
(1+8\Lambda\beta)\,\beta^2\ \ge\ \sum_{a\in\mathcal S}|\langle\chi_a,b\rangle|^2\ \ge\ (1-N^{-\theta/3})^2\,\frac{N^2}8\sum_{a\in\mathcal S}d_a^2 .
```

The pairs in $`\mathcal S`$ are different clusters, so the $`d_a`$ are $`K`$ different internal gaps. Their squares add up to at least $`\sum_{a\le K}d_{(a)}^2`$. With $`\Gamma=\beta^2/N`$, (13), and $`k'=\min(k,\lceil(1-N^{-\theta/3})k\rceil)`$,

```math
\Gamma_{N,k}\ \ge\ (1-4N^{-\theta/3})\,A_{N,k'} . \tag{14}
```

This holds on the good event, in both cases of the assumption, for $`N\ge N_0(\theta)`$. By Lemma 1 (c), $`A_{N,k'}/A_{N,k}\to1`$ in probability. So for every $`\epsilon\gt 0`$

```math
\Pr\{\Gamma_{N,k}\lt (1-\epsilon)A_{N,k}\}\to0. \tag{15}
```

This is the lower half of Theorem 1. $`\square`$

## 5. Upper bound

This section follows Sections 2 and 3 of [P], written with explicit constants and for $`k\le N^\kappa`$ with any fixed $`\kappa\lt 1`$.

### 5.1 Choice of pairs

Let $`w=1/(NL^2)`$ and $`D_0=4Lk/N^2`$. Call two consecutive detunings an isolated pair when no third detuning is within $`w`$ of either of them. The expected number of non-isolated consecutive pairs with gap at most $`D_0`$ is at most $`N^3\cdot2D_0\cdot2w=16k/L`$ (count ordered triples $`(x,y,z)`$ with $`|x-y|\le D_0`$ and $`|x-z|\le w`$). So it is at most $`J=\lfloor k/\sqrt L\rfloor`$ with high probability. By Lemma 1 (a) for $`2k`$, $`d_{(2k)}\le2Lk/N^2\le D_0`$ with high probability. Then among the $`k+J\le2k`$ smallest gaps at least $`k`$ are isolated. Let $`P_1,\dots,P_k`$ be the $`k`$ isolated pairs with the smallest gaps $`d_a`$, and $`m_a`$ their midpoints. Then

```math
d_a\le D_0,\qquad\frac N8\sum_{a=1}^kd_a^2\le A_{N,k+J}. \tag{16}
```

Since $`D_0/w\to0`$, isolated pairs are disjoint, and every detuning outside $`P_a`$ and every $`m_c`$ with $`c\ne a`$ has distance more than $`w`$ from $`m_a`$. For $`m_c`$ this holds because both points of $`P_c`$ are on the same side of $`P_a`$ and farther than $`w`$ from it.

On (E1), at most $`6L`$ detunings are within $`1/N`$ of $`m_a`$, and at most $`6L`$ in each shell of distances between $`q/N`$ and $`(q+1)/N`$. For the midpoints the same holds with $`12L`$, since each has a detuning within $`D_0\le1/N`$. Hence for $`N`$ large

```math
\sum_{j\notin P_a}\frac1{|m_a-\omega_j|}+\sum_{c\ne a}\frac1{|m_a-m_c|}\le20NL^3,\qquad\sum_{j\notin P_a}\frac1{|m_a-\omega_j|^2}+\sum_{c\ne a}\frac1{|m_a-m_c|^2}\le20N^2L^5. \tag{17}
```

Indeed the first shell gives $`18L\cdot NL^2`$ and $`18L\cdot N^2L^4`$. The others give at most $`18LN(1+L)`$ and $`36LN^2`$.

### 5.2 Eigenvectors from the Richardson equations

For complex $`z`$ not equal to a detuning put $`B(z)=\sum_j\sigma_j^+/(z-\omega_j)`$, and let $`|0\rangle=|g\cdots g\rangle`$.

**Lemma 10.** Let $`z_1,\dots,z_k`$ be distinct and different from all detunings. Put $`\Psi=\prod_aB(z_a)|0\rangle`$, $`\Psi_a=\prod_{c\ne a}B(z_c)|0\rangle`$ and $`c_a=\sum_j\frac1{z_a-\omega_j}-2\sum_{c\ne a}\frac1{z_a-z_c}`$. Then

```math
H\Psi-\Big(\sum_az_a\Big)\Psi=-\frac iN\,S^+\sum_a(c_a-iN)\Psi_a .
```

*Proof.* $`[D,B(z)]=\sum_j\omega_j\sigma_j^+/(z-\omega_j)=zB(z)-S^+`$ and $`D|0\rangle=0`$, so $`D\Psi=(\sum_az_a)\Psi-S^+\sum_a\Psi_a`$. Next $`[S^-,B(z)]=h(z)`$ with $`h(z)=\sum_j(1-2n_j)/(z-\omega_j)`$, and

```math
[h(z),B(z')]=-2\sum_j\frac{\sigma_j^+}{(z-\omega_j)(z'-\omega_j)}=-2\,\frac{B(z')-B(z)}{z-z'} .
```

Move $`S^-`$ to the right through the product, and then each $`h(z_a)`$ through the factors $`B(z_c)`$ with $`c\gt a`$. The operators $`B`$ commute with each other. On the vacuum $`h(z_a)|0\rangle=\sum_j\frac1{z_a-\omega_j}|0\rangle`$. The commutator for $`a\lt c`$ contributes $`-\frac2{z_a-z_c}\Psi_a+\frac2{z_a-z_c}\Psi_c=-\frac2{z_a-z_c}\Psi_a-\frac2{z_c-z_a}\Psi_c`$. So $`S^-\Psi=\sum_ac_a\Psi_a`$. Combine the two results, using $`-S^+=-\frac iN S^+(-iN)`$. $`\square`$

So if $`c_a=iN`$ for all $`a`$ and $`\Psi\ne0`$, then $`\sum_az_a`$ is an eigenvalue of $`H`$ on the $`k`$ sector.

### 5.3 Solution of the equations

Write $`z_a=m_a+t_a`$. The two poles in $`P_a`$ contribute $`2t_a/(t_a^2-d_a^2/4)`$ to $`c_a`$. With

```math
R_a(t)=\sum_{j\notin P_a}\frac1{m_a+t_a-\omega_j}-2\sum_{c\ne a}\frac1{m_a+t_a-m_c-t_c},
```

the equations $`c_a=iN`$ hold if $`t=F(t)`$, where

```math
F_a(t)=\tfrac12\big(iN-R_a(t)\big)\big(t_a^2-d_a^2/4\big), \tag{18}
```

and $`|t_a|\lt d_a/2`$. Consider the closed polydisc $`\mathcal D=\{|t_a|\le NL^4d_a^2\text{ for all }a\}`$. Since $`NL^4d_a\le4L^5k/N\to0`$, on $`\mathcal D`$ we have $`|t_a|\le d_a/4`$, and this is much smaller than $`w`$. So every denominator in $`R_a`$ is at least half of its value at $`t=0`$. With (17), on $`\mathcal D`$,

```math
|R_a(t)|\le80NL^3,\qquad|R_a(t)-R_a(t')|\le320N^2L^5\max_c|t_c-t'_c| . \tag{19}
```

For the second bound, a difference of reciprocals is at most $`4|x-x'|`$ over the squared distance, with $`|x-x'|\le2\max_c|t_c-t_c'|`$ and a factor 2 in the second sum.

*Self-map.* $`|F_a(t)|\le\frac12\cdot81NL^3\cdot\frac5{16}d_a^2\le NL^4d_a^2`$ for $`N`$ large.

*Contraction.* The Lipschitz constant of $`F`$ in the maximum norm is at most $`\frac12\cdot320N^2L^5\cdot\frac5{16}D_0^2+\frac12\cdot81NL^3\cdot2NL^4D_0^2\le131N^2L^7D_0^2=2096L^9k^2/N^2\to0`$.

So $`F`$ has a fixed point $`t\in\mathcal D`$. The roots $`z_a`$ are distinct and avoid the detunings, because $`0\lt |t_a\pm d_a/2|`$ and all other distances are at least half of $`w`$.

*Imaginary part.* $`R_a(0)`$ is real. From (18),

```math
\Big|\mathrm{Im}\,t_a+\frac{Nd_a^2}8\Big|\le\tfrac12\cdot81NL^3|t_a|^2+\tfrac18|R_a(t)-R_a(0)|\,d_a^2 .
```

With $`|t_a|\le NL^4d_a^2`$, the first term is at most $`41N^3L^{11}D_0^2\,d_a^2`$, and the second is at most $`40N^2L^5\cdot NL^4D_0^2\,d_a^2`$. Both are $`Nd_a^2`$ times a factor of order at most $`L^{13}k^2/N^2\to0`$. Hence, uniformly in $`a`$,

```math
-\mathrm{Im}\,t_a=\frac{Nd_a^2}8(1+o(1)). \tag{20}
```

### 5.4 The vector is not zero

Choose one site $`i_a`$ in each $`P_a`$. The coefficient of $`\Psi`$ at the configuration $`\{i_1,\dots,i_k\}`$ is the permanent of the matrix with entries $`1/(z_a-\omega_{i_c})`$. Multiply row $`a`$ by $`z_a-\omega_{i_a}\ne0`$. The new matrix $`M`$ has unit diagonal. Since $`|z_a-\omega_{i_a}|\le d_a`$, its absolute off-diagonal row sums are at most $`\eta=2D_0\cdot20NL^3=160L^4k/N\to0`$ by (17).

**Lemma 11.** If a complex matrix $`M`$ has unit diagonal and absolute off-diagonal row sums at most $`\eta\leq1/4`$, then its permanent is not zero.

*Proof.* For an index set $`I`$ let $`p(I)`$ be the permanent of the principal submatrix on $`I`$, with $`p(\varnothing)=1`$. We show $`|p(I)|\ge\frac12|p(I\setminus\{i\})|`$ for all $`i\in I`$ and $`p(I)\neq0`$, by induction on $`|I|`$. For $`|I|=1`$ it is clear. In general expand by the cycle that contains $`i`$. The fixed point gives $`p(I\setminus\{i\})`$. A cycle of length $`q\ge2`$ on a set $`Z\ni i`$ gives its weight times $`p(I\setminus Z)`$. By induction, removing the $`q-1`$ other elements of $`Z`$ from $`I\setminus\{i\}`$ one at a time, $`|p(I\setminus Z)|\le2^{q-1}|p(I\setminus\{i\})|`$. The absolute weights of all cycles of length $`q`$ through $`i`$ add up to at most $`\eta^q`$, since they are among the closed walks of $`q`$ off-diagonal steps from $`i`$. The total relative correction is at most $`\sum_{q\ge2}2^{q-1}\eta^q=\frac{2\eta^2}{1-2\eta}\le\frac14`$. So $`|p(I)|\ge\frac34|p(I\setminus\{i\})|\gt 0`$. $`\square`$

### 5.5 Conclusion

With high probability $`\sum_az_a`$ is an eigenvalue of $`H`$ on the $`k`$ sector. By (20) and (16) its width is $`(1+o(1))\frac N8\sum_ad_a^2\le(1+o(1))A_{N,k+J}`$. Since $`J\le k/\sqrt L`$, Lemma 1 (c) gives $`A_{N,k+J}/A_{N,k}\to1`$ in probability. This proves Theorem 2. With (15) and Lemma 1 (b) it proves Theorem 1. $`\blacksquare`$

## 6. Remarks

1. *Where the lower bound stops.* The conditions on $`k`$ enter through $`\Lambda\beta\to0`$ and through class III. There the number of clusters of three or more points with a gap below $`g`$ is about $`N^3gs`$ and must be $`o(k)`$, while $`k\beta^2/(Ng)`$ must be $`o(k)`$ and $`s`$ must be much larger than $`\beta/N`$. These three conditions are compatible only for $`k`$ below $`N^{4/7}`$. The range $`N^{4/7}\le k`$ of the lower bound stays open here. The upper bound holds for all $`k\le N^\kappa`$ with $`\kappa\lt 1`$.
2. *Rates.* Bound (14) has the relative error $`4N^{-\theta/3}`$, with $`\theta=1/14`$ at $`k=\lfloor\sqrt N\rfloor`$. This is far from the true finite-size error, and we claim no rate.
3. *Single samples.* The theorem is a statement in probability. It does not say that $`\Gamma_{N,k}\approx A_{N,k}`$ for every choice of detunings. If three detunings are very close to each other, two of the smallest gaps share a site and cannot both hold a singlet, and $`\Gamma_{N,k}`$ can be much larger than $`A_{N,k}`$. For $`k\le N^\kappa`$ such triples are too few to matter (Section 5.1). At small $`N`$ the ratio can also be below one.
4. *No completeness is used.* The lower bound treats an arbitrary eigenvalue. It does not assume that the Richardson equations give all eigenvectors.

## References

[P] X. Zhang and Z. Cui, *Frequency pairs and the slowest radiative decay*, proof.md in https://github.com/DelicateNorman/random-detunings-collective-loss at commit d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4.

[D] J. Dukelsky, S. Pittel and G. Sierra, *Exactly solvable Richardson-Gaudin models for many-body quantum systems*, arXiv:nucl-th/0405011. The charges $`R_j`$ are the standard ones of these models, here with an imaginary coupling. Lemma 2 proves all that is used.
