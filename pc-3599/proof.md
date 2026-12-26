# n equal-charge quasihole generators at every level of the chiral hierarchy

## Summary of the answers

Let $`e/q`$ be the smallest quasihole charge of the state at filling $`\nu`$, and $`m\ge3`$.

- **Some common charge (Theorem 1, every $`K`$, every $`n\ge2`$).** Every chiral hierarchy state admits $`n`$ hole generators of equal charge in one sector, with integer spin differences and independent correlators for arbitrarily large sizes. The common charge in this theorem is large, and at such a charge the number of generators is not limited by $`n`$. The same proof gives any number $`J`$.
- **The smallest charge $`e/q`$.** Here the answer depends on the state. If all $`p_j=2`$ (the series $`\nu=n/(n(m-1)+1)`$) there are $`n`$ generators at charge $`e/q`$ (Theorem 2). At level two with $`p_1\ge4`$, for example at $`\nu=4/11`$, there is exactly one (Theorem 3). So the statement "every level-$`n`$ state has $`n`$ generators at charge $`e/q`$" is false.
- **Level two completely (Theorem 3).** The smallest charge that carries two generators is $`(p_1-1)e/q`$, and it carries exactly two. At $`\nu=4/11`$ this is $`3e/11`$.

The count concerns the insertions that the question names: vertices labelled by lattice vectors, their hole derivatives and displaced copies, and finite combinations of these. Other descendants, for example current modes acting on a vertex, are not treated.

Hole vectors with negative entries are included in Theorem 3. Their correlators are singular, because the pole at the hole does not cancel in the antisymmetrization.

## 0. Setting

**Matrix.** Level $`n\ge 2`$, $`m`$ odd, $`p_1,\dots,p_{n-1}\ge 2`$ even. Put $`q_b=p_{b-1}-2\ge 0`$ for $`2\le b\le n`$ and $`S_a=\sum_{b=2}^{a}q_b`$ (so $`S_1=0`$).
By eq. (22) of arXiv:1601.01697 with all $`\sigma_j=+1`$,

```math
K_{aa}=m+S_a,\qquad K_{ab}=m-1+S_{\min(a,b)}\quad(a\ne b).
```

With $`t=(1,\dots,1)`$ and $`u_b`$ the indicator vector of $`\{b,\dots,n\}`$ this reads

```math
K=I+(m-1)\,tt^T+\sum_{b=2}^{n}q_b\,u_bu_b^T. \tag{1}
```

So $`K`$ is positive definite for $`m\ge 1`$. Off-diagonal entries are even and diagonal entries are odd.
The signs $`\sigma_j=+1`$ are forced by positive definiteness. If $`\sigma_j=-1`$, the rows $`j,j+1`$ give the principal minor
$`A(A-p_j+2)-(A+1)^2=-Ap_j-1`$ with $`A=K_{jj}`$, which is negative when $`A\gt 0`$.
The case $`m\ge 3`$ is the chiral construction of arXiv:0712.3848, where the parent has $`t_1=3,5,\dots`$. The case $`m=1`$ is treated in section 9.

**Correlators.** Let $`l\in\mathbb Z_{\ge0}^n`$ and let $`N\in\mathbb Z_{\ge0}^n`$ be group sizes with $`N_e=\sum_aN_a`$ electrons. The correlator of the electron operators
$`V_a=\partial^{a-1}e^{iQ_a\cdot\phi}`$ with one hole vertex $`l`$ at $`\eta`$, without its Gaussian factor and with all derivatives on the left as in eqs. (64)-(66) of arXiv:1601.01697, is

```math
\Psi_{l,N}(z,\eta)=\sum_{g}(-1)^{\mathrm{inv}(g)}\prod_i\partial_{z_i}^{g_i-1}\Big[\prod_{i\lt j}(z_i-z_j)^{K_{g_ig_j}}\prod_i(z_i-\eta)^{l_{g_i}}\Big]. \tag{2}
```

The sum runs over all maps $`g:\{1,\dots,N_e\}\to\{1,\dots,n\}`$ that take the value $`a`$ exactly $`N_a`$ times, and $`\mathrm{inv}(g)`$ counts pairs $`i\lt j`$ with $`g_i\gt g_j`$.
This is the full antisymmetrization divided by $`\prod_aN_a!`$. Indeed permutations inside a group give equal terms because $`K_{aa}`$ is odd,
and factors between different groups have even powers, so their order does not matter.
$`\Psi_{l,N}`$ is a polynomial, so it is nonsingular. It is antisymmetric in $`z`$.

**Highest powers.** Put $`E_a(N)=(KN)_a-K_{aa}-(a-1)+l_a`$. This is the highest power of a coordinate of group $`a`$ in the presence of the hole
(eq. (14) of arXiv:0712.3848 plus $`l_a`$). The sizes are fixed there by requiring that the highest powers of all groups are equal "up to terms of order one". We use sizes for which they are exactly equal.

**Period.** Define $`R\in\mathbb Z^n`$ by $`R_n=1`$ and $`R_{a}=R_{a+1}+q_{a+1}\sum_{b\gt a}R_b`$, which is eq. (16) of arXiv:0712.3848. All $`R_a\ge1`$. Put $`|R|=\sum_aR_a`$ and $`c=R_1+(m-1)|R|`$.

**Lemma 1.** $`KR=c\,t`$. Hence $`K^{-1}t=R/c`$ and the filling is $`t^TK^{-1}t=|R|/c`$.

*Proof.* By (1), $`(KR)_a=(m-1)|R|+R_a+\sum_{b=2}^aq_bT_b`$ with $`T_b=\sum_{d\ge b}R_d`$. The recursion says $`R_{a+1}+q_{a+1}T_{a+1}=R_a`$, so $`R_a+\sum_{b\le a}q_bT_b`$ does not depend on $`a`$ and equals $`R_1`$. ∎

## 1. Theorem 1: a common charge for every K

Let $`m\ge3`$ be odd, $`n\ge2`$, and let $`J\ge2`$ be any integer. The question is the case $`J=n`$. Put

```math
M=Jp_1,\quad Y=(m+J)M,\quad V_a=Y+K_{aa}+a-1,\quad N^j=(M-j)e_1+je_2,\quad l^j=V-KN^j\qquad(0\le j\le J-1),
```

and for $`s=0,1,2,\dots`$ let $`N^j(s)=N^j+sR`$, $`\Phi_s=Y+sc`$, $`\Psi_{j,s}=\Psi_{l^j,N^j(s)}`$.

**Theorem 1.**

1. The $`l^j`$ are distinct, have nonnegative entries and lie in one class modulo $`K\mathbb Z^n`$. They have the same charge $`e\,R\cdot l^0/c\gt 0`$. The spins satisfy
   $`\frac12l^{jT}K^{-1}l^j-\frac12l^{0T}K^{-1}l^0=\frac{p_1}2j^2-j(M+p_1-1)`$. These are integers and strictly decrease in $`j`$.
2. For each $`s`$ all $`J`$ correlators have the same number of electrons $`M+s|R|`$, and $`E_a=\Phi_s`$ for all groups $`a`$ and all $`j`$. So they live in the same space of polynomials with powers $`0,\dots,\Phi_s`$ in each coordinate.
3. For every $`s\ge0`$ and every fixed $`\eta_0`$: if a finite relation $`\sum_{j}\sum_{k\ge0}c_{jk}\,\partial_\eta^k\Psi_{j,s}(\cdot,\eta_0)=0`$ holds, then $`c_{j0}=0`$ for all $`j`$.
4. If in addition only orders $`k\le\kappa_j(s)=\sum_aN^j_a(s)\,(l^j_a-a+1)`$ occur, then all $`c_{jk}=0`$. Moreover $`\kappa_j(s)\ge JM(M+s|R|)`$.

**Meaning.** The generators $`l^j`$ do not depend on $`s`$. By part 3 the $`J`$ correlators at a fixed hole position are nonzero and linearly independent for every $`s`$. No one of them is a combination of the others, of derivatives of any of them of any order, or of displaced copies
$`\Psi_{i,s}(\cdot,\eta')`$, $`i\ne j`$. For displacements note that $`\Psi_{i,s}`$ is a polynomial in $`\eta`$, so a displaced copy is a finite Taylor sum of $`\partial_\eta^k\Psi_{i,s}(\cdot,\eta_0)`$.
With $`J=n`$ this answers the question with yes for every positive definite chiral hierarchy matrix with $`m\ge3`$. For $`m=1`$, $`n\ge2`$ the family of states is empty, because all homogeneous correlators vanish at large size (section 9).

**Size of the charge.** The question sets no bound on the common charge, and Theorem 1 uses this. For $`\nu=2/5`$ ($`m=3`$, $`p_1=2`$, $`n=2`$) we have $`M=4`$, $`Y=20`$, $`l^0=(11,16)`$, $`l^1=(12,15)`$, and the common charge is $`27e/5`$. These vectors are composites of many fundamental holes. The number of generators at such a charge is not limited by $`n`$, because $`J`$ is arbitrary. The small charges, where the level $`n`$ matters, are treated in section 8.

**Where the content lies.** At a large charge the lattice part is easy. By (5) below the correlators have different total degrees, so plain linear independence follows as soon as they are not zero. The substance is that they are not zero for arbitrarily large sizes, and that they are independent modulo derivatives.

## 2. Parts 1 and 2

Let $`\mu=e_2-e_1`$. Then $`N^j=N^0+j\mu`$ and $`l^j=l^0-jK\mu`$, so all $`l^j`$ are in one class. They are distinct since $`K`$ is invertible. Since $`t\cdot\mu=0`$, the charge $`t^TK^{-1}l^j`$ is constant, and by Lemma 1 it equals $`R\cdot l^0/c`$.

*Nonnegativity.* We show the stronger bound

```math
l^j_a-(a-1)\ge JM\quad\text{for all }a,j. \tag{3}
```

We have $`l^j_a-(a-1)=Y+K_{aa}-(M-j)K_{a1}-jK_{a2}`$. For $`a=1`$ the subtracted part is $`(M-j)m+j(m-1)\le mM`$. For $`a=2`$ it is $`(M-j)(m-1)+j(m+q_2)=(m-1)M+j(p_1-1)\le mM`$ because $`j(p_1-1)\lt Jp_1=M`$. For $`a\ge3`$ it is
$`(M-j)(m-1)+j(m-1+q_2)`$, which is smaller than for $`a=2`$. Since $`Y=(m+J)M`$, (3) follows. In particular the charge is positive.

*Spins.* $`\frac12l^{jT}K^{-1}l^j=\frac12l^{0T}K^{-1}l^0-j\,\mu\cdot l^0+\frac{j^2}2\mu^TK\mu`$. Here $`\mu^TK\mu=K_{11}+K_{22}-2K_{12}=q_2+2=p_1`$ and
$`\mu\cdot l^0=l^0_2-l^0_1=(K_{22}+1-(m-1)M)-(K_{11}-mM)=M+p_1-1`$. The step from $`j`$ to $`j+1`$ is $`-(M+p_1-1)+(2j+1)p_1/2`$. It is negative because $`(2j+1)p_1/2\lt Jp_1=M`$. It is an integer because $`p_1`$ is even.

*Part 2.* $`\sum_aN^j_a(s)=M+s|R|`$. Since $`KN^j(s)+l^j=V+sc\,t`$, we get $`E_a=V_a+sc-K_{aa}-(a-1)=Y+sc`$. That the powers stay between $`0`$ and $`\Phi_s`$ is Lemma 2. ∎

*Total degrees.* $`\Psi_{j,s}`$ is homogeneous in $`(z,\eta)`$ of degree $`T_j(s)=l\cdot N-\sum_aN_a(a-1)+B(N)`$ with $`B(N)=\frac12N^TKN-\frac12\sum_aN_aK_{aa}`$, at $`N=N^j(s)`$, $`l=l^j`$. From $`\sum_aN_aE_a=N_e\Phi_s`$ we get $`l\cdot N-\sum_aN_a(a-1)=N_e\Phi_s-2B(N)`$. Hence

```math
T_j(s)=N_e\Phi_s-B(N^j(s)),\qquad 2T_j(s)-N_e\Phi_s=\kappa_j(s). \tag{4}
```

Next, $`B(N^j(s))-B(N^0(s))=j\mu^TKN^0(s)+\frac{j^2}2p_1-\frac j2(K_{22}-K_{11})`$. Here $`\mu^TKR=0`$ and $`\mu^TKMe_1=-M`$. So

```math
T_j(s)-T_0(s)=j(M-1)-\tfrac{p_1}2j(j-1). \tag{5}
```

This does not depend on $`s`$. The step from $`j`$ to $`j+1`$ is $`M-1-p_1j=p_1(J-j)-1\gt 0`$. So $`T_j`$ increases strictly with $`j`$ and $`0\le T_j-T_i\le(J-1)M`$ for $`j\ge i`$.
By (3), $`\kappa_j(s)\ge JM\,N_e`$.

## 3. Extraction of highest powers

Put $`f_a(x)=(x+1)(x+2)\cdots(x+a-1)`$, a polynomial of exact degree $`a-1`$, with $`f_1=1`$.

**Lemma 2.** Let $`E=\max\{E_a(N):N_a\ge1\}`$ and suppose $`E\ge0`$. As a polynomial in $`z_1`$, $`\Psi_{l,N}`$ has degree at most $`E`$, and the coefficient of $`z_1^E`$ is

```math
\sum_{a:\,N_a\ge1,\,E_a(N)=E}(-1)^{N_1+\dots+N_{a-1}}f_a(E)\,\Psi_{l,N-e_a}(z_2,\dots,z_{N_e},\eta).
```

*Proof.* Take a term of (2) with $`g_1=a`$. The bracket has degree $`D=\sum_{j\gt 1}K_{ag_j}+l_a=E_a(N)+a-1`$ in $`z_1`$. The coefficient of $`z_1^D`$ is the bracket for the remaining electrons with sizes $`N-e_a`$, with sign $`+`$ since $`z_1`$ is always the first entry of a difference. The operator $`\partial_{z_1}^{a-1}`$ lowers the degree to $`E_a(N)`$ with factor $`f_a(E_a(N))`$, and gives zero if $`E_a(N)\lt 0`$. The other derivatives commute with this. Finally $`\mathrm{inv}(g)`$ equals the number of $`j\gt 1`$ with $`g_j\lt a`$, which is $`N_1+\dots+N_{a-1}`$, plus the inversions of the remaining labels. ∎

**Words.** A word $`w=(w_1,\dots,w_k)`$ from a state $`N`$ means that one electron of group $`w_1`$ is removed, then one of group $`w_2`$, and so on. Its exponent sequence is $`\lambda_r(w)=E_{w_r}(N-e_{w_1}-\dots-e_{w_{r-1}})`$. A word is *feasible* if no group size becomes negative. For *free* words this condition is dropped. The content of $`w`$ is the vector of letter counts. Sequences are compared lexicographically.

**Lemma 3.** Let $`k\le N_e`$, let $`\lambda=(\lambda_1,\dots,\lambda_k)`$ be the largest exponent sequence of feasible words of length $`k`$ from $`N`$, and let $`W`$ be the set of feasible words that attain it.

(a) For every $`\nu\in\mathbb Z_{\ge0}^k`$ with $`\nu\gt \lambda`$, the coefficient of $`z_1^{\nu_1}\cdots z_k^{\nu_k}`$ in $`\Psi_{l,N}`$ is zero as a polynomial in the other variables and $`\eta`$.

(b) If all $`\lambda_r\ge0`$, the coefficient of $`z_1^{\lambda_1}\cdots z_k^{\lambda_k}`$ in $`\Psi_{l,N}`$ is

```math
\sum_{w\in W}\epsilon(w)\prod_{r=1}^kf_{w_r}(\lambda_r)\ \Psi_{l,N-\mathrm{content}(w)}(z_{k+1},\dots,\eta),
```

where $`\epsilon(w)=(-1)^{\mathrm{inv}(w)}\epsilon'`$ and $`\epsilon'=\pm1`$ depends only on $`N`$ and the content of $`w`$.

*Proof.* Let $`E`$ be the maximum in Lemma 2. Then $`\lambda_1=E`$.

(a) Induction on $`k`$. If $`\nu_1\gt E`$, the coefficient of $`z_1^{\nu_1}`$ is zero. For $`E\ge0`$ this is Lemma 2. For $`E\lt 0`$ every term of (2) is killed by its derivative in $`z_1`$, so $`\Psi_{l,N}=0`$. If $`\nu_1=E`$, then $`k\ge2`$ and by Lemma 2 the coefficient of $`z_1^E`$ is a combination of the $`\Psi_{l,N-e_a}`$ with $`E_a(N)=E`$. The largest sequence of length $`k-1`$ from $`N-e_a`$ is at most $`(\lambda_2,\dots,\lambda_k)`$, which is smaller than $`(\nu_2,\dots,\nu_k)`$. So the induction hypothesis applies to each of them.

(b) Induction on $`k`$. By Lemma 2 the coefficient of $`z_1^{E}`$ is a sum over the letters $`a`$ with $`E_a(N)=E`$. If the largest sequence from $`N-e_a`$ equals $`(\lambda_2,\dots,\lambda_k)`$, the induction hypothesis gives the contribution of the words in $`W`$ that start with $`a`$. If it is smaller, the contribution is zero by (a). The sign of step $`r`$ is $`(-1)`$ to the number of electrons with label smaller than $`w_r`$ that are still present. These are the later letters of $`w`$ with smaller label, which add up to $`\mathrm{inv}(w)`$ over all steps, and the electrons with smaller label in the final state. The total of the second kind depends only on the content and on $`N`$. ∎

## 4. The walk between two uniform states

Consider free words from a state with $`E_a=e_0`$ for all $`a`$. After letters with counts $`x`$ have been removed, (1) gives

```math
E_a=e_0-(m-1)|x|-x_a-\sum_{b=2}^aq_bX_b,\qquad X_b=\sum_{d\ge b}x_d .
```

So $`\lambda_r(w)=v_r(w)-(m-1)(r-1)`$, where the *value* of letter $`a`$ is $`v=e_0-x_a-\sum_{b=2}^aq_bX_b`$. Comparing exponent sequences of equal length is the same as comparing value sequences.
Values and $`R`$ depend only on $`n`$ and $`q=(q_2,\dots,q_n)`$. We call this the system $`\mathcal S(n,q)`$ with start $`e_0`$. By Lemma 1, after removal of content $`R`$ all values equal $`e_0-R_1`$.

**Layers.** Let $`r\ge1`$ be maximal with $`q_2=\dots=q_r=0`$, and $`L=\{1,\dots,r\}`$. If $`r\lt n`$ put $`h=q_{r+1}\gt 0`$. The labels $`r+1,\dots,n`$ are called the rest. Note:

- The value of a letter $`a\in L`$ is $`e_0-x_a`$. So the letters $`a`$ in a word take the values $`e_0,e_0-1,e_0-2,\dots`$ in this order, whatever the other letters do.
- The value of a rest letter is $`v'-hk`$. Here $`k`$ is the number of earlier rest letters and $`v'`$ is its value in the system $`\mathcal S(n-r,(q_{r+2},\dots,q_n))`$ with start $`e_0`$, applied to the subword of rest letters. It does not depend on the letters of $`L`$.
- The vector $`R'`$ of the smaller system is $`(R_{r+1},\dots,R_n)`$, and $`R_1=\dots=R_r=\rho`$ with $`\rho=R_{r+1}+hK'`$, $`K'=|R'|`$.

**Proposition 4.** Let $`v^*`$ be the largest value sequence of free words of length $`|R|`$ in $`\mathcal S(n,q)`$, and $`W`$ the set of words that attain it.

(a) $`v^*`$ is weakly decreasing with $`v^*_1=e_0`$ and all entries at least $`\theta=e_0-R_1+1`$. Every word in $`W`$ has content $`R`$.

(b) If $`r=n`$, then $`W`$ consists of the words in which, for each value $`z=e_0,\dots,\theta`$ in turn, the labels $`1,\dots,n`$ appear once each in arbitrary order. If $`r\lt n`$, let $`v'^*`$ and $`W'`$ belong to the smaller system and put $`M_k=v'^*_k-h(k-1)`$ for $`1\le k\le K'`$. Then $`e_0=M_1\gt M_2\gt \dots\gt M_{K'}\ge\theta`$. A word is in $`W`$ exactly if it is a sequence of blocks, one for each value $`z=e_0,\dots,\theta`$ in this order, where the block of $`z`$ contains the labels $`1,\dots,r`$ once each, and also the letter $`b_k`$ if $`z=M_k`$, in arbitrary order inside the block, with $`(b_1,\dots,b_{K'})\in W'`$.

*Proof.* Induction on the number of layers.

*One layer.* The word is a shuffle of $`n`$ sequences $`e_0,e_0-1,\dots`$, one per label. At each step the largest available value is taken in a largest sequence, and the choice among equal values does not change what follows. So the largest sequence is the sorted one, in which each value appears $`n`$ times, and it is attained exactly by the stated words. Here $`|R|=n\rho`$ with $`\rho=R_1=1`$, since all $`q_b=0`$.

*Several layers.* By induction $`v'^*`$ is weakly decreasing, so $`M_k`$ is strictly decreasing, with $`M_1=e_0`$. By (a) for the smaller system $`v'^*_{K'}\ge e_0-R_{r+1}+1`$, so $`M_{K'}\ge e_0-R_{r+1}+1-h(K'-1)=\theta+h\gt \theta`$. We use two facts on the rest letters of any word, with values $`G_1,G_2,\dots`$ in order of appearance.

- (F1) $`(G_1,\dots,G_k)\le(M_1,\dots,M_k)`$ lexicographically for $`k\le K'`$. Otherwise the rest subword, extended to length $`K'`$, would beat $`v'^*`$.
- (F2) If $`(G_1,\dots,G_{K'})=(M_1,\dots,M_{K'})`$, then the subword is in $`W'`$, has content $`R'`$, and the next rest letter has value $`e_0-R_{r+1}-hK'=e_0-\rho=\theta-1`$.

Let $`V^*`$ be the weakly decreasing arrangement of the multiset that contains each integer in $`[\theta,e_0]`$ exactly $`r`$ times and in addition $`M_1,\dots,M_{K'}`$. Its length is $`r\rho+K'=|R|`$.
Let $`w`$ be a word of length $`|R|`$ with value sequence different from $`V^*`$. Let $`i`$ be the first position where they differ, $`v=V^*_i\ge\theta`$, and suppose the value $`u`$ of $`w`$ at position $`i`$ satisfies $`u\gt v`$. The first $`i-1`$ values of $`w`$ are those of $`V^*`$. They contain all entries of $`V^*`$ larger than $`v`$ with their multiplicities, and otherwise only entries equal to $`v`$. Let $`\kappa`$ be the number of $`k`$ with $`M_k\gt v`$.

*Step 1. Among the first $`i-1`$ letters, the rest letters with value larger than $`v`$ have exactly the values $`M_1,\dots,M_\kappa`$, and they are the first $`\kappa`$ rest letters.* The first $`i-1`$ values are weakly decreasing, so the rest letters with value larger than $`v`$ come first among the rest letters. Call their values $`g_1\ge g_2\ge\dots`$. Each label in $`L`$ takes a given value at most once. So for each $`z\gt v`$ in $`[\theta,e_0]`$ the number of $`g`$'s equal to $`z`$ is at least the number of $`M`$'s equal to $`z`$. Suppose the lists $`(g_k)`$ and $`(M_1,\dots,M_\kappa)`$ differ and let $`k`$ be the first index where they do. If $`k\le\kappa`$, then by (F1) $`g_k\lt M_k`$ or $`g_k`$ does not exist. Then no $`g`$ equals $`M_k`$, because $`g_1,\dots,g_{k-1}`$ are larger and the later ones are smaller. This contradicts the count. If $`k=\kappa+1`$, then $`g_k\gt v`$. When $`\kappa\lt K'`$ we have $`M_{\kappa+1}\le v`$, which contradicts (F1). When $`\kappa=K'`$, (F2) gives $`g_k=\theta-1\lt v`$, a contradiction.

*Step 2.* By Step 1 and the multiplicities, each label in $`L`$ has already taken every value in $`[\theta,e_0]`$ that is larger than $`v`$. So its next value is at most $`v`$, and the letter at position $`i`$ is a rest letter. Let $`k_0`$ be the number of rest letters among the first $`i-1`$. The values of rest letters number $`\kappa+1,\dots,k_0`$ equal $`v`$, and rest letter number $`k_0+1`$ has value $`u\gt v`$. So rest letter number $`\kappa+1`$ has value at least $`v`$. By (F2) this excludes $`\kappa=K'`$. By (F1), $`G_{\kappa+1}\le M_{\kappa+1}\le v`$. So $`G_{\kappa+1}=v=M_{\kappa+1}`$ and $`k_0\ge\kappa+1`$. Then rest letter number $`\kappa+2`$ exists among the first $`i`$ letters and has value at least $`v`$. If $`\kappa+1=K'`$ this contradicts (F2). If $`\kappa+1\lt K'`$ then $`M_{\kappa+2}\lt v`$ and this contradicts (F1).

So $`u\lt v`$, and $`V^*`$ is an upper bound for all value sequences. The words described in (b) have value sequence $`V^*`$, because values of $`L`$-letters and of rest letters do not depend on how the two kinds are shuffled. So $`v^*=V^*`$.

*All words of $`W`$.* Let $`w`$ have value sequence $`V^*`$. The argument of Step 1 with $`v`$ replaced by $`\theta-1`$ and with all $`|R|`$ letters shows that the rest letters have exactly the values $`M_1,\dots,M_{K'}`$. (In the case $`k=K'+1`$ use that no value of $`w`$ is below $`\theta`$.) So by (F2) the rest subword is in $`W'`$. By the multiplicities each label in $`L`$ takes every value in $`[\theta,e_0]`$ once. Since the sequence is weakly decreasing, $`w`$ has the block form of (b). The content is $`\rho`$ for each label in $`L`$ and $`R'`$ for the rest, which is $`R`$. ∎

**Proposition 5.** Let $`k_0\ge0`$ and let $`f_1,\dots,f_n`$ be real polynomials with $`\deg f_a=k_0+a-1`$. For $`1\le i\le|R|`$ let $`D_i`$ be the functional $`D_if=\int f^{(k_0)}d\mu_i`$, where the $`\mu_i`$ are nonzero finite positive measures with compact supports, and every point of $`\mathrm{supp}\,\mu_i`$ is larger than every point of $`\mathrm{supp}\,\mu_{i+1}`$. Then

```math
\Sigma=\sum_{w\in W}(-1)^{\mathrm{inv}(w)}\prod_{i=1}^{|R|}D_if_{w_i}\ne0 .
```

*Proof.* Induction on the number of layers. Use the block form of $`W`$. Let $`I_z`$ be the set of positions of the block of value $`z`$. These are consecutive intervals of positions.

*Signs.* Consider pairs of positions in two different blocks. Two labels in $`L`$: each block contains all of $`L`$ once, so the number of inversions between two blocks is fixed. One label in $`L`$ and one rest label: the rest label is larger, so the pair is an inversion exactly if the rest letter is in the earlier block. This count is fixed. Two rest labels: these pairs give $`\mathrm{inv}(b_1,\dots,b_{K'})`$. Inside a block the sign is that of the arrangement relative to increasing order. So the sum over the orders inside each block gives determinants:

```math
\Sigma=\pm\prod_{z\notin\{M_k\}}\det\big[D_if_a\big]_{a\in L,\,i\in I_z}\cdot\sum_{b\in W'}(-1)^{\mathrm{inv}(b)}\prod_{k=1}^{K'}D'_kf_{b_k},
```

where $`D'_kf`$ is the determinant of size $`r+1`$ with rows $`f_1,\dots,f_r,f`$ and columns $`D_i`$, $`i\in I_{M_k}`$. If $`r=n`$, the last sum is absent.

*Blocks without rest letter.* By multilinearity the determinant is $`\int\det[f_a^{(k_0)}(x_i)]\prod_id\mu_i(x_i)`$. The polynomials $`f_1^{(k_0)},\dots,f_r^{(k_0)}`$ have exact degrees $`0,\dots,r-1`$, so the integrand is a nonzero constant times the Vandermonde product of the $`x_i`$. On the product of the ordered supports this product has constant sign and no zero. So the determinant is not zero.

*Blocks with rest letter.* In the same way $`D'_kf=C\int\mathrm{Vdm}(x)\,f^{(k_0)}[x_0,\dots,x_r]\prod_id\mu_i(x_i)`$, where $`C\ne0`$ and $`f^{(k_0)}[x_0,\dots,x_r]`$ is the divided difference of order $`r`$. This is the standard expression of a divided difference as a quotient of determinants. By the Hermite-Genocchi formula

```math
f^{(k_0)}[x_0,\dots,x_r]=\int_{\tau_i\ge0,\ \sum\tau_i=1}f^{(k_0+r)}\big(\textstyle\sum_i\tau_ix_i\big)\,d\tau .
```

So $`D'_kf=C'\int f^{(k_0+r)}d\mu'_k`$ with $`C'\ne0`$, where $`\mu'_k`$ is the image of the positive measure $`|\mathrm{Vdm}(x)|\prod_id\mu_i(x_i)\,d\tau`$ under $`(x,\tau)\mapsto\sum_i\tau_ix_i`$. It is nonzero, finite and positive. Its support lies in the convex hull of the supports of $`\mu_i`$, $`i\in I_{M_k}`$. For $`k\lt k'`$ all positions in $`I_{M_k}`$ come before all positions in $`I_{M_{k'}}`$. So these hulls are strictly ordered as required.

The polynomials $`f_{r+1},\dots,f_n`$ have degrees $`(k_0+r)+a-1`$ for $`a=1,\dots,n-r`$. So the last sum is, up to a nonzero factor, the sum $`\Sigma`$ of the smaller system with $`k_0`$ replaced by $`k_0+r`$. It is nonzero by induction. ∎

**Corollary 6.** Let $`m\ge2`$. Let $`l,N`$ be nonnegative with $`E_a(N)=Y'\ge0`$ for all $`a`$. Then there is an exponent sequence $`\lambda`$ of length $`|R|`$ and a number $`C\ne0`$, both depending only on $`K`$ and $`Y'`$, such that the coefficient of $`z_1^{\lambda_1}\cdots z_{|R|}^{\lambda_{|R|}}`$ in $`\Psi_{l,N+R}`$ is $`\pm C\,\Psi_{l,N}`$. The sign depends only on $`N`$ and $`K`$.

*Proof.* By Lemma 1, $`E_a(N+R)=Y'+c`$ for all $`a`$. By Proposition 4 the largest free words of length $`|R|`$ have content $`R`$. They are feasible since $`N+R\ge R`$, so they are also the largest feasible words. The exponents $`\lambda_i=v^*_i-(m-1)(i-1)`$ are strictly decreasing because $`m\ge2`$. The last letter $`b`$ leads to a state with $`E_b=Y'`$, so $`\lambda_{|R|}=Y'+K_{bb}\gt 0`$. Lemma 3 applies, and all words of $`W`$ lead to $`\Psi_{l,N}`$. Its factor is $`\pm\sum_{w\in W}(-1)^{\mathrm{inv}(w)}\prod_if_{w_i}(\lambda_i)`$, which is nonzero by Proposition 5 with $`k_0=0`$ and $`\mu_i`$ the unit mass at $`\lambda_i`$. ∎

For $`m=1`$ the $`\lambda_i`$ inside a block coincide and the determinants vanish. This is where $`m\ge3`$ enters.

## 5. The base sizes

**Lemma 7.** Let $`\mathcal J\subset\{0,\dots,J-1\}`$ be nonempty, and for $`j\in\mathcal J`$ let $`c_j\ne0`$ and $`0\le k_j\le(J-1)M`$. Then $`\sum_{j\in\mathcal J}c_j\partial_\eta^{k_j}\Psi_{j,0}\ne0`$.

*Proof.* Put $`\delta=p_1-1`$, so $`M=J(\delta+1)`$. In the state $`N^j=(M-j)e_1+je_2`$ all $`E_a=Y`$. Feasible words use only the letters 1 and 2. By section 4 the values of the letters 1 are $`Y,Y-1,Y-2,\dots`$ (there are $`M-j`$ of them) and those of the letters 2 are $`Y,Y-\delta,\dots,Y-(j-1)\delta`$. The two lists do not influence each other. So the largest value sequence is the decreasing arrangement of both lists.

Let $`j^*=\max\mathcal J`$.

*Case $`j^*=0`$.* The sum is $`c_0\partial_\eta^{k_0}\Psi_{0,0}`$ with $`\Psi_{0,0}=\prod_{i\lt j}(z_i-z_j)^m\prod_i(z_i-\eta)^{l^0_1}`$. Its highest power of $`\eta`$ is $`l^0_1M`$ with coefficient $`\pm\prod(z_i-z_j)^m\neq0`$. Since $`k_0\le(J-1)M\lt l^0_1M`$ by (3), the derivative is not zero.

*Case $`j^*\ge1`$.* Put $`\theta=Y-(j^*-1)\delta`$ and $`\ell=(j^*-1)\delta+1+j^*`$. Let $`M'=M-j^*-(j^*-1)\delta-1`$. Since $`j^*\le J-1`$, $`M'\ge J(\delta+1)-(J-1)-(J-2)\delta-1=2\delta\ge2`$. So in the state $`N^{j^*}`$ there are exactly $`\ell`$ letters with value at least $`\theta`$, namely all $`j^*`$ letters 2 and $`(j^*-1)\delta+1`$ letters 1. The largest words of length $`\ell`$ consist of these letters in decreasing order of value. The only freedom is the order of the two letters 1, 2 at each of the $`j^*`$ values $`Y-i\delta`$, $`0\le i\lt j^*`$. All of them lead to the state $`M'e_1`$. The exponents satisfy $`\lambda_i\ge\theta-(m-1)(\ell-1)\ge Y-M-(m-1)M=JM\gt 0`$.
The two orders at positions $`i,i+1`$ give, with $`f_1=1`$ and $`f_2(x)=x+1`$, the signed sum $`f_2(\lambda_{i+1})-f_2(\lambda_i)=-(m-1)`$. The other inversions are the same for all these words. So by Lemma 3 the coefficient of $`z_1^{\lambda_1}\cdots z_\ell^{\lambda_\ell}`$ in $`\Psi_{j^*,0}`$ is

```math
\pm(m-1)^{j^*}\prod_{i\lt j}(z'_i-z'_j)^m\prod_i(z'_i-\eta)^{l_1^{j^*}}
```

with $`M'`$ remaining electrons $`z'`$.

For $`j\in\mathcal J`$ with $`j\lt j^*`$ the largest value sequence of length $`\ell`$ from $`N^j`$ is strictly smaller. Indeed $`N^j`$ also has all letters 1 with value at least $`\theta`$, because $`M-j\geq M-j^*`$. The two decreasing arrangements agree on values above $`Y-j\delta`$. The value $`Y-j\delta\ge\theta`$ occurs twice for $`j^*`$ and once for $`j`$. So at the first difference the entry for $`j`$ is smaller. By Lemma 3(a) the coefficient of $`z_1^{\lambda_1}\cdots z_\ell^{\lambda_\ell}`$ in $`\Psi_{j,0}`$ is zero as a polynomial in the other variables and $`\eta`$.

Taking this coefficient commutes with $`\partial_\eta`$. So the coefficient in $`\sum_jc_j\partial_\eta^{k_j}\Psi_{j,0}`$ is $`\pm c_{j^*}(m-1)^{j^*}\partial_\eta^{k_{j^*}}`$ of a function whose highest power of $`\eta`$ is $`l_1^{j^*}M'`$ with nonzero coefficient. Since $`k_{j^*}\le(J-1)M\lt l_1^{j^*}M'`$ by (3), it is not zero. ∎

## 6. Lowering is injective

**Lemma 8.** Let $`g`$ be a homogeneous polynomial of degree $`D`$ in $`N_e`$ variables, of degree at most $`\Phi`$ in each variable, and $`P=\sum_i\partial_{z_i}`$. If $`0\le k\le2D-N_e\Phi`$ and $`P^kg=0`$, then $`g=0`$.

*Proof.* On the space of polynomials of degree at most $`\Phi`$ in each variable the operators $`S^-=P`$, $`S^+=\sum_i(\Phi z_i-z_i^2\partial_i)`$, $`S^z=\sum_i(z_i\partial_i-\Phi/2)`$ satisfy $`[S^z,S^\pm]=\pm S^\pm`$ and $`[S^+,S^-]=2S^z`$. So this finite-dimensional space is a direct sum of irreducible spin representations. $`g`$ has weight $`\omega=D-N_e\Phi/2`$ and $`k\le2\omega`$. A nonzero component of $`g`$ in a representation of spin $`S\ge\omega`$ is mapped by $`(S^-)^k`$ to weight $`\omega-k\ge-\omega\ge-S`$, so its image is not zero. ∎

## 7. Parts 3 and 4

By (2), $`\Psi_{j,s}(z,\eta)=\varphi_j(z_1-\eta,\dots)`$ with $`\varphi_j(z)=\Psi_{j,s}(z,0)`$. So $`\partial_\eta^k\Psi_{j,s}(z,\eta_0)=((-P)^k\varphi_j)(z-\eta_0)`$. A relation at the fixed position $`\eta_0`$ is therefore the same as $`\sum c_{jk}(-P)^k\varphi_j=0`$. This is the same as the relation at all $`\eta`$. Since $`\varphi_j`$ is homogeneous of degree $`T_j=T_j(s)`$, the relation splits into its homogeneous parts

```math
\sum_{j:\,T_j\ge T}c_{j,T_j-T}\,(-P)^{T_j-T}\varphi_j=0\qquad\text{for each }T. \tag{6}
```

*Part 3.* Suppose $`c_{i0}\ne0`$. Take $`T=T_i`$ in (6), and let $`\mathcal J`$ be the set of $`j`$ with $`T_j\ge T_i`$ and $`c_{j,T_j-T_i}\ne0`$. It contains $`i`$. By (5) the orders $`k_j=T_j-T_i`$ satisfy $`0\le k_j\le(J-1)M`$. So
$`\sum_{j\in\mathcal J}c_{j,k_j}\partial_\eta^{k_j}\Psi_{j,s}=0`$ for all $`z,\eta`$. If $`s\ge1`$, take the coefficient of the monomial of Corollary 6 with $`N=N^j(s-1)`$ and $`Y'=\Phi_{s-1}`$. This monomial and $`C`$ are the same for all $`j`$. The result is $`\sum_{j\in\mathcal J}\pm c_{j,k_j}\partial_\eta^{k_j}\Psi_{j,s-1}=0`$. After $`s`$ steps we get a relation of the form excluded by Lemma 7. So all $`c_{i0}=0`$.

*Part 4.* Suppose some coefficient is not zero. Choose $`T`$ such that (6) has a nonzero coefficient, let $`\mathcal J`$ be the set of $`j`$ with $`c_{j,T_j-T}\ne0`$, and let $`i\in\mathcal J`$ have the smallest order $`k_i=T_i-T`$. Put $`\psi=\sum_{j\in\mathcal J}c_{j,T_j-T}(-P)^{T_j-T_i}\varphi_j`$. Then $`P^{k_i}\psi=0`$. By Lemma 2 and antisymmetry each $`\varphi_j`$ has degree at most $`\Phi_s`$ in each variable, and $`P`$ keeps this. $`\psi`$ is homogeneous of degree $`T_i`$, and $`k_i\le\kappa_i(s)=2T_i-N_e\Phi_s`$ by (4). By Lemma 8, $`\psi=0`$. This is a relation in which $`\varphi_i`$ has order $`0`$ and coefficient $`c_{i,k_i}\ne0`$. It contradicts part 3. The bound on $`\kappa_j(s)`$ was shown after (5). ∎

## 8. Small charges

### 8.1 The unit of charge

**Lemma 9.** The charges $`e\,t^TK^{-1}l`$, $`l\in\mathbb Z^n`$, are exactly the integer multiples of $`e/c`$. Moreover $`\gcd(|R|,c)=1`$, so $`\nu=|R|/c`$ is in lowest terms and $`c=q`$. The nonnegative vectors of charge $`e/q`$ are the unit vectors $`e_a`$ with $`R_a=1`$. There are $`n`$ of them if and only if all $`p_j=2`$.

*Proof.* The charge is $`eR\cdot l/c`$ by Lemma 1, and $`R_n=1`$. Let $`T_a=\sum_{b\ge a}R_b`$ and $`T_{n+1}=0`$. From $`R_a=T_a-T_{a+1}`$ and the recursion for $`R`$ we get $`T_a=p_aT_{a+1}-T_{a+2}`$ for $`a\lt n`$. So $`\gcd(T_1,T_2)=\gcd(T_2,T_3)=\dots=\gcd(T_n,0)=1`$. Since $`R_1=T_1-T_2`$ and $`c=R_1+(m-1)T_1`$, $`\gcd(T_1,c)=\gcd(T_1,R_1)=\gcd(T_1,T_2)=1`$. If $`l\ge0`$ and $`R\cdot l=1`$, then $`l=e_a`$ with $`R_a=1`$, because all $`R_a\ge1`$. If all $`q_b=0`$ then all $`R_a=1`$. If some $`q_{b}\gt 0`$ then $`R_{b-1}\geq R_b+q_b\gt 1`$. ∎

### 8.2 The cluster lemma

In this subsection and the next, $`K`$ belongs to the class

```math
\mathcal C:\quad p_1=\dots=p_{n-2}=2,\qquad p_{n-1}=p\ge2\ \text{even}.
```

It contains all states with all $`p_j=2`$ (take $`p=2`$) and all states of level two. Put $`g=m-1\ge2`$ and $`q_n=p-2`$. In this class $`K_{ab}=g+\delta_{ab}+q_n\delta_{an}\delta_{bn}`$ and $`R=(p-1,\dots,p-1,1)`$.
We allow any $`l\in\mathbb Z^n`$ in (2). Then $`\Psi_{l,N}`$ is a rational function with poles only at $`z_i=\eta`$. For sizes $`N`$ let $`w(N)=\sum_a(a-1)N_a`$, the total number of derivatives in (2).

**Lemma 10.** Let $`V(y)=\prod_{1\le j\lt k\le s}(y_j-y_k)`$ and $`g\ge1`$. Then $`V(\partial)V^g\ne0`$.

*Proof.* On real polynomials let $`\langle f,h\rangle=f(\partial)h|_{y=0}`$. Monomials are orthogonal with positive norms, so this is an inner product. The operator $`\partial_i`$ is the adjoint of multiplication by $`y_i`$. So $`\langle V(\partial)V^g,V^{g-1}\rangle=\langle V^g,V\,V^{g-1}\rangle=\langle V^g,V^g\rangle\gt 0`$. ∎

**Lemma 11.** Let $`K\in\mathcal C`$. Let $`N^{(1)},\dots,N^{(k)}`$ be size vectors with the same number $`N_e\ge1`$ of electrons, each weakly decreasing ($`N_1\ge N_2\ge\dots\ge N_n\ge0`$), with pairwise different $`w(N^{(i)})`$. Let $`l^{(1)},\dots,l^{(k)}\in\mathbb Z^n`$ be arbitrary. Then for every fixed $`\eta`$ the functions $`\Psi_{l^{(i)},N^{(i)}}(\cdot,\eta)`$ are linearly independent. In particular each of them is not zero.

*Proof.* Suppose $`\sum_ix_i\Psi_{l^{(i)},N^{(i)}}=0`$ with not all $`x_i=0`$. Among the $`i`$ with $`x_i\neq0`$ take the one with the largest $`w`$, and write $`N=N^{(i)}`$, $`l=l^{(i)}`$. Form clusters $`C_1,\dots,C_{N_1}`$ of electrons, where $`C_\alpha`$ has $`s_\alpha=\#\{b:N_b\ge\alpha\}`$ members. The total number of members is $`\sum_bN_b=N_e`$. Number the electrons cluster by cluster. Put $`z_j=X_\alpha+\varepsilon y_j`$ for $`j\in C_\alpha`$, with distinct $`X_\alpha\ne\eta`$, and expand in $`\varepsilon\to0`$.

*Lower bound for every size vector.* Let $`N'`$ be any size vector with $`N_e`$ electrons and $`l'\in\mathbb Z^n`$. Take a term of (2) for $`N'`$, and let $`c^{(\alpha)}_b`$ be the number of members of $`C_\alpha`$ with label $`b`$. The bracket is $`\varepsilon^D`$ times a function that is analytic at $`\varepsilon=0`$, where

```math
D=\sum_\alpha\Big[g\binom{s_\alpha}2+\sum_b\binom{c_b^{(\alpha)}}2+q_n\binom{c_n^{(\alpha)}}2\Big]\ \ge\ D_0:=g\sum_\alpha\binom{s_\alpha}2 .
```

Each derivative $`\partial_{z_j}=\varepsilon^{-1}\partial_{y_j}`$ lowers the order by at most one. So $`\Psi_{l',N'}`$ has order at least $`D_0-w(N')`$ in $`\varepsilon`$. For the other indices with $`x_{i'}\neq0`$ we have $`w(N^{(i')})\lt w(N)`$, so they have order larger than $`D_0-w(N)`$.

*The coefficient of $`\varepsilon^{D_0-w(N)}`$ for $`N`$.* Only terms with $`D=D_0`$ contribute, that is, all $`c^{(\alpha)}_b\le1`$. Then for every $`t`$

```math
\sum_{b\le t}N_b=\sum_\alpha\sum_{b\le t}c^{(\alpha)}_b\le\sum_\alpha\min(s_\alpha,t)=\sum_{b\le t}\#\{\alpha:s_\alpha\ge b\}=\sum_{b\le t}N_b .
```

The last step uses that $`N`$ is weakly decreasing, so $`s_\alpha\ge b`$ if and only if $`N_b\ge\alpha`$. So $`\sum_{b\le t}c_b^{(\alpha)}=\min(s_\alpha,t)`$ for all $`\alpha,t`$, which means that $`C_\alpha`$ carries exactly the labels $`1,\dots,s_\alpha`$, once each. The terms are products of one bijection for each cluster. The number of inversions between different clusters is the same for all of them. All derivatives must act on the factors inside the clusters. In every such term the exponent between two members of one cluster is $`g`$, and the factors between clusters and with the hole become functions of $`X`$ and $`\eta`$ that do not depend on the bijections. So the coefficient is

```math
\pm\prod_{\alpha\lt \beta}(X_\alpha-X_\beta)^{\gamma_{\alpha\beta}}\prod_\alpha(X_\alpha-\eta)^{l_1+\dots+l_{s_\alpha}}\ \prod_\alpha\det\big[\partial_{y_j}^{b-1}\big]_{j\in C_\alpha,\,1\le b\le s_\alpha}V(y_{C_\alpha})^g
```

with integers $`\gamma_{\alpha\beta}`$. The determinant is $`\pm V(\partial)`$, so by Lemma 10 this is not zero. Hence $`x_i=0`$, a contradiction. ∎

### 8.3 Theorem 2: n generators at charge (p-1)e/q

**Theorem 2.** Let $`K\in\mathcal C`$ with $`m\ge3`$ and put $`l^a=(K-(m-1)tt^T)e_a`$. So $`l^a=e_a`$ for $`a\lt n`$ and $`l^n=(p-1)e_n`$. Let $`N^*`$ be strictly decreasing with $`N^*_n\ge1`$, and $`\Psi_a=\Psi_{l^a,N^*-e_a}`$ for $`a=1,\dots,n`$.

1. The $`l^a`$ are distinct, nonnegative, in one class modulo $`K\mathbb Z^n`$, and have the same charge $`(p-1)e/q`$. The spins of $`l^1,\dots,l^{n-1}`$ are equal, and the spin of $`l^n`$ is higher by the integer $`(p-2)/2`$.
2. All $`\Psi_a`$ have the same number of electrons and the same vector $`K(N^*-e_a)+l^a=KN^*-(m-1)t`$, so the highest power of each group is the same for all $`a`$.
3. For every fixed $`\eta_0`$ the functions $`\partial_\eta^k\Psi_a(\cdot,\eta_0)`$ with $`1\le a\le n`$ and $`0\le k\le l^a\cdot(N^*-e_a)`$ are linearly independent. All higher derivatives vanish.

In particular, **if all $`p_j=2`$, the unit vectors $`e_1,\dots,e_n`$ give $`n`$ generators at the smallest charge $`e/q`$.** They are the $`n`$ fundamental holes, and their primary spins are equal.

*Sizes.* $`N^*=sR+(n,n-1,\dots,1)`$ with $`s=0,1,2,\dots`$ is strictly decreasing and grows without bound. By Lemma 1 the highest powers of the groups differ by amounts that do not depend on $`s`$. So these sizes satisfy the homogeneity condition "up to terms of order one" of arXiv:0712.3848.

*Proof.* 1. $`l^a-l^1=K(e_a-e_1)`$ because $`t\cdot(e_a-e_1)=0`$. The charge is $`R\cdot l^a/c=(p-1)/q`$. For $`a\geq2`$ the spin difference is $`(e_a-e_1)\cdot l^1+\frac12(e_a-e_1)^TK(e_a-e_1)=-1+\frac12(K_{11}+K_{aa}-2K_{1a})=\frac12q_n\delta_{an}`$ if $`n\ge2`$. (For $`n=2`$, $`a=2`$ the same computation holds with $`K_{12}=m-1`$.)

2. $`K(N^*-e_a)+l^a=KN^*-(m-1)tt^Te_a=KN^*-(m-1)t`$.

3. $`\Psi_a`$ is a polynomial. Its highest possible power of $`\eta`$ is $`h_a=l^a\cdot(N^*-e_a)`$, with coefficient $`\pm\Psi_{0,N^*-e_a}`$, the correlator without hole. The sizes $`N^*-e_a`$ are weakly decreasing, have the same number of electrons, and $`w(N^*-e_a)=w(N^*)-(a-1)`$ are pairwise different. So by Lemma 11 the $`n`$ functions $`\Psi_{0,N^*-e_a}`$ are linearly independent. Suppose a relation $`\sum c_{ak}\partial_\eta^k\Psi_a(\cdot,\eta_0)=0`$ with $`k\le h_a`$ holds. As in section 7 it holds for all $`\eta`$ and splits into homogeneous parts, and in each part every $`a`$ occurs with at most one order $`k_a`$. Take a part with a nonzero coefficient. The derivative $`\partial_\eta^{k_a}\Psi_a`$ has $`\eta`$-degree $`h_a-k_a\ge0`$ with highest coefficient a nonzero multiple of $`\Psi_{0,N^*-e_a}`$. Let $`h`$ be the largest $`h_a-k_a`$ among the $`a`$ with $`c_{ak_a}\ne0`$. The coefficient of $`\eta^h`$ is a combination of the functions $`\Psi_{0,N^*-e_a}`$ with $`h_a-k_a=h`$ and nonzero coefficients. It is not zero, a contradiction. ∎

### 8.4 Hole vectors with a negative entry are singular

**Lemma 12.** Let $`K\in\mathcal C`$ with $`m\ge3`$. Let $`l\in\mathbb Z^n`$ have a negative entry, and let $`N`$ be strictly decreasing with $`N_n\ge1`$. Then $`\Psi_{l,N}(\cdot,\eta)`$ has a pole at $`z_1=\eta`$. Its order is $`\omega=\max\{a-1-l_a:l_a\lt 0\}`$, and the coefficient of $`(z_1-\eta)^{-\omega}`$ is

```math
\sum_{a:\,l_a\lt 0,\ a-1-l_a=\omega}\pm\,l_a(l_a-1)\cdots(l_a-a+2)\ \Psi_{l+Ke_a,\,N-e_a}(z_2,\dots,z_{N_e},\eta)\ \neq0 .
```

*Proof.* Consider the terms of (2) with $`g_1=a`$, for generic $`z_2,z_3,\dots`$. If $`l_a\ge0`$ they are regular at $`z_1=\eta`$. If $`l_a\lt 0`$, the bracket is $`(z_1-\eta)^{l_a}H`$ with $`H`$ regular, and $`\partial_{z_1}^{a-1}`$ gives the leading term $`l_a(l_a-1)\cdots(l_a-a+2)(z_1-\eta)^{l_a-a+1}H|_{z_1=\eta}`$. The numerical factor is not zero because $`l_a\lt 0`$. In $`H|_{z_1=\eta}`$ the factors with electron 1 are $`\prod_{j\gt 1}(\eta-z_j)^{K_{ag_j}}=\pm\prod_{j\gt 1}(z_j-\eta)^{K_{ag_j}}`$, with a sign that depends only on $`a`$ and $`N_a`$. The derivatives in the other coordinates commute with setting $`z_1=\eta`$. So the sum over the remaining labels gives $`\pm\Psi_{l+Ke_a,N-e_a}`$. The sizes $`N-e_a`$ are weakly decreasing and nonnegative, have the same number of electrons, and their $`w`$ are pairwise different. By Lemma 11 the combination is not zero. ∎

### 8.5 Theorem 3: level two completely

Let $`n=2`$, $`m\ge3`$, $`p=p_1`$, so $`R=(p-1,1)`$ and $`q=(p-1)+(m-1)p`$. We call sizes *allowed* for a hole vector $`l`$ if $`|E_1(N)-E_2(N)|\le C_0`$ for a fixed constant $`C_0`$. This is the homogeneity condition of arXiv:0712.3848. The vectors of charge $`de/q`$ are

```math
l^{(u)}=(u,\ d-(p-1)u)=(0,d)+uK\mu,\qquad \mu=e_1-e_2,\ u\in\mathbb Z.
```

They all lie in one class. For a given number of electrons and given $`KN+l`$ their sizes are $`N^{(u)}=N^{(0)}-u\mu`$.

**Theorem 3.** Let $`n=2`$, $`p\ge4`$ even, $`m\ge3`$ odd.

1. Let $`1\le d\le p-2`$. The vector $`(0,d)`$ gives a nonzero polynomial correlator for all large allowed sizes. Every other vector of charge $`de/q`$ gives a singular correlator for all large allowed sizes. So among the vertex insertions there is exactly one generator at each charge $`de/q`$ below $`(p-1)e/q`$, in particular at $`e/q`$.
2. Let $`1\le d\le p-2`$. For every finite set of $`u`$ and all sufficiently large allowed sizes: if a combination $`\sum_{u,k}c_{uk}\partial_\eta^k\Psi_{l^{(u)},N^{(u)}}(\cdot,\eta_0)`$ has no pole at $`z_1=\eta_0`$, then $`c_{uk}=0`$ for all $`u\ne0`$. So combinations of singular insertions, their derivatives and displaced copies do not give a further generator. (For displaced copies, poles at different hole positions are separate, so the statement applies at each position.)
3. At charge $`(p-1)e/q`$ there are exactly two vectors with nonsingular correlators, $`(0,p-1)`$ and $`(1,0)`$, for all large allowed sizes. Their correlators are independent in the sense of Theorem 2, and their spins differ by $`(p-2)/2`$. So $`(p-1)e/q`$ is the smallest charge with two generators.

*Proof.* The difference $`E_1(N)-E_2(N)`$ equals $`N_1-(p-1)N_2`$ up to a constant that depends on $`l`$. So for allowed sizes $`N_2\to\infty`$ and $`N_1-N_2\to\infty`$ as $`N_e\to\infty`$. For any fixed $`u`$ all sizes $`N^{(u)}`$ and $`N^{(u)}-e_a`$ are then strictly decreasing with positive entries.

1. A nonnegative vector of charge $`de/q`$ satisfies $`(p-1)l_1+l_2=d\lt p-1`$, so it is $`(0,d)`$. Its correlator is a polynomial and is not zero by Lemma 11. All other vectors have a negative entry and Lemma 12 applies.

3. For $`d=p-1`$ the nonnegative solutions are $`(0,p-1)`$ and $`(1,0)`$. The other vectors are singular by Lemma 12. The rest is Theorem 2 with $`N^*=N^{(0)}+e_2=N^{(1)}+e_1`$, which is strictly decreasing for large allowed sizes.

2. We may take $`\eta_0=0`$ by translation. If the combination is regular at $`z_1=0`$, then so are its homogeneous parts. In the part of degree $`T`$ each $`u`$ occurs with one order $`k_u=T_u-T\ge0`$, where $`T_u`$ is the total degree of $`\Psi_{l^{(u)},N^{(u)}}`$. Suppose some $`u\ne0`$ occurs with a nonzero coefficient. For $`u\ge1`$ the only negative entry of $`l^{(u)}`$ is the second, and for $`u\le-1`$ it is the first. So by Lemma 12 the pole orders are

```math
\omega_u=1-d+(p-1)u\ (u\ge1),\qquad\omega_u=-u\ (u\le-1),
```

and $`\partial_\eta^{k}`$ raises the order by $`k`$ and multiplies the leading coefficient by a nonzero number. From $`T=\frac12N^TKN+l\cdot N-\frac12\sum_aN_aK_{aa}-N_2`$ and $`\frac12N^TKN+l\cdot N=\frac12v^TK^{-1}v-\frac12l^TK^{-1}l`$ with $`v=KN+l`$ fixed, we get, using $`\mu^TK\mu=p`$ and $`K_{22}-K_{11}=p-2`$,

```math
T_u-T_0=ud-\tfrac12pu^2-\tfrac12pu .
```

So the order of the pole of $`\partial_\eta^{k_u}\Psi_{l^{(u)},N^{(u)}}`$ is $`\omega_u+T_u-T=T_0-T+G(w_u)`$ with $`G(w)=w(d-1)-\frac12pw(w+1)`$, where $`w_u=u-1`$ for $`u\ge1`$ and $`w_u=u`$ for $`u\le-1`$. The $`w_u`$ are pairwise different integers. Since $`G`$ is a quadratic polynomial, it takes each value at most twice. So the highest pole order is attained by one or two values of $`u`$. By Lemma 12 the coefficients are nonzero multiples of $`\Psi_{l^{(u)}+Ke_a,\,N^{(u)}-e_a}`$ with $`a=2`$ for $`u\ge1`$ and $`a=1`$ for $`u\le-1`$. In both cases the sizes are $`N^{(0)}-e_1-w_u\mu`$. They are strictly decreasing for large allowed sizes, have the same number of electrons, and different $`w`$-weights. By Lemma 11 the highest pole does not cancel, a contradiction. ∎

**Example $`\nu=4/11`$.** Here $`m=3`$, $`p=4`$, 
```math
K=\begin{pmatrix}3&2\\2&5\end{pmatrix},
```
$`R=(3,1)`$, $`q=11`$. The vectors of charge $`e/11`$ are $`(u,1-3u)`$. The vector $`(0,1)`$ is the only generator. The vector $`(1,-2)`$ is in the same sector and its spin is higher by 1. Its correlator has a pole of order 3 at the hole with leading coefficient $`\pm2\,\Psi_{(3,3),N-e_2}\ne0`$. The smallest charge with two generators is $`3e/11`$, with the vectors $`(0,3)`$ and $`(1,0)`$, whose spins differ by 1. At $`\nu=2/5`$ two generators exist already at $`e/5`$ by Theorem 2.

**What is not decided at small charge.** For $`n\ge3`$ and some $`p_j\gt 2`$, Lemma 9 gives fewer than $`n`$ nonnegative vectors at $`e/q`$. For $`K\in\mathcal C`$ Lemma 12 excludes the vectors with negative entries for strictly decreasing sizes. For other sizes and for $`K\notin\mathcal C`$ these vectors are not excluded here. For $`K\notin\mathcal C`$ the vectors $`(K-(m-1)tt^T)e_a`$ are still nonnegative with equal charge $`R_1e/q\lt e`$, but the independence of the correlators without hole for the sizes $`N^*-e_a`$ is not proved here.

**Remark (what Theorem 1, part 4 leaves out).** The highest possible order of a nonzero $`\eta`$-derivative is at most $`l^j\cdot N^j(s)`$, and $`\kappa_j(s)=l^j\cdot N^j(s)-\sum_aN^j_a(s)(a-1)`$. Relations that involve only orders in this last interval are not excluded by part 4. They do not matter for the question, because part 3 has no restriction on the orders. In Theorem 2 all orders are covered.

## 9. Scope: m = 1

**Proposition 13.** Let $`m=1`$, $`n\ge2`$, fix $`l\ge0`$ and a constant $`C_0`$. For all sizes $`N`$ with $`|E_a(N)-\Phi|\le C_0`$ for all $`a`$ (some $`\Phi`$) and $`N_e`$ large enough, $`\Psi_{l,N}=0`$.

*Proof.* $`KN=\Phi t+O(1)`$, so $`N_e=t^TK^{-1}KN=\Phi|R|/c+O(1)`$. For $`m=1`$, $`c=R_1`$, and $`|R|\ge R_1+1`$ because $`n\ge2`$. So $`\Phi+C_0\lt N_e-1`$ for large $`N_e`$. By Lemma 2 (and its proof when $`E\lt 0`$) $`\Psi_{l,N}`$ has degree less than $`N_e-1`$ in each variable. An antisymmetric polynomial is divisible by $`\prod_{i\lt j}(z_i-z_j)`$, which has degree $`N_e-1`$ in each variable. So $`\Psi_{l,N}=0`$. ∎

For $`m=1`$, $`n\ge2`$ the filling $`|R|/c`$ is larger than 1. No lowest-Landau-level state with homogeneous density exists, with or without holes. These matrices are not chiral hierarchy states in the sense of arXiv:0712.3848, whose parents are $`t_1=3,5,\dots`$ and whose fillings are at most 1. For $`n=1`$ there is nothing to prove, because one vertex is needed.

## 10. Relation to earlier work

- arXiv:1601.01697, section V.1.2, says about hole operators: "there is always one with the minimal charge $`e/q`$ for a state with $`\nu=p/q`$. We believe that at level $`n`$ in the hierarchy one can always find $`n`$ distinct hole operators with the same charge and that only differ by integer units of conformal spin." The second sentence does not name the common charge, but it follows the remark on the minimal charge. We therefore answer both readings. Theorem 1 confirms the belief for some common charge. Theorems 2 and 3 show for which of the states treated there it holds at $`e/q`$. Its footnote 51 says "We have not tried to prove this in general, but we have tested several nontrivial cases of $`K`$-matrices of rank two and three."
- arXiv:0712.3848, section III, contains the rule "take the coordinate with the highest power, then the next" for the thin-torus limit, and the sizes $`R`$ in eq. (16). It breaks ties by a convention and does not discuss whether tied orders cancel. Propositions 4 and 5 determine the complete set of tied orders and prove that their signed sum is not zero. That, the family $`l^j`$, the triangularity in Lemma 7 and the use of Lemma 8 are the new parts for Theorem 1. For small charges the new parts are the cluster lemma (Lemma 11) with its positivity argument, and Theorems 2 and 3.
- arXiv:1708.00763, end of section IV, says that for nonabelian hierarchy states the quasihole operators are generically not linearly independent. That concerns states with several symmetrized layers. The present theorems are about the abelian chiral hierarchy only.
