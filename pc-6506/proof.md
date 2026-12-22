# The fixed-density phase diagram for steep Mie pairs

## 0. Setting and results

For real $n>m>3$ put $d=n-m$ and
$$f(s)=\frac{m e^{-ns}-n e^{-ms}}{n-m},\qquad E(L)=\sum_{\{x,-x\}\subset L\setminus 0} f(\ln|x|).$$
This is the energy of the problem (the factor 1/2 is absorbed by counting pairs $\pm x$ once). The function $f$ has its
minimum $-1$ at $s=0$. The covolume of $L$ is $V$. A *class* is a lattice up to orthogonal maps. A *contact* is a pair $\pm x$ with $|x|=1$.
FCC, BCT, SH are as in the problem. BCO is body-centred orthorhombic with three unequal axes, and mC is base-centred monoclinic.
"Exactly" a symmetry type means that the orthogonal group of the lattice has order 48 (FCC), 8 (BCO), 16 (BCT), 4 (mC), 24 (SH).

**Theorem A (steep pairs).** For every $\varepsilon>0$ and every $0<\tau_1<\tau_0=1/100$ there is $M$ such that for all real $n>m\ge M$ (no upper bound
on $n/m$, no gap between $n$ and $m$) the minimizer of $E$ at covolume $V$ exists, is unique as a class, and is

1. FCC for every $0<V\le 1/\sqrt2$,
2. exactly BCO for $1/\sqrt2+\varepsilon\le V\le 3/4-\varepsilon$,
3. exactly BCT, and neither FCC nor BCC, for $V=\tfrac34e^{\tau/n}$ with $\tau_1\le\tau\le\tau_0$,
4. exactly mC for $3/4+\varepsilon\le V\le\sqrt3/2-\varepsilon$,
5. SH for every $V\ge\sqrt3/2+\varepsilon$, with no upper limit on $V$.

So every steep pair has at least five phases, in the order FCC, BCO, BCT, mC, SH as $V$ grows. All transitions lie within $\varepsilon$ of the three
covolumes $1/\sqrt2$, $3/4$, $\sqrt3/2$. In particular FCC to SH (Conjecture 1 in arXiv:2611.19696) and FCC to BCT to SH both fail for
every steep pair.

*What Theorem A does not say.* The number $M$ is not computed, so Theorem A makes no statement about any explicit pair. Inside the windows a finite pair can have another phase than the limit
suggests. For example, at $(96,48)$ and $V=0.72$ a floating-point search finds FCC (energy $-5.621777$, group of order 48) and not BCO, although $0.72$ lies in $(1/\sqrt2,3/4)$. At $V=0.74$ it finds BCO. This does not
contradict part 2. It means that $M(\varepsilon)$ must exceed 48 when $\varepsilon\le0.0128<0.72-1/\sqrt2$, if the search is right.

*Width of the proved BCT range.* Part 3 covers $\frac34e^{\tau_1/n}\le V\le\frac34e^{1/(100n)}$. Its length is less than $0.0076/n$ and shrinks to 0 as $n$ grows. At $n=96$ it is less than $8\cdot10^{-5}$. We do not prove how far the BCT phase extends beyond it.

Part 2 is the result of issue #4944. It is proved again here because the same argument gives it. Parts 1, 3, 4, 5 are new to our knowledge.

**Theorem B (explicit pairs, computer assisted).** For $(n,m)=(24,12)$ and every $V\in[0.872,0.888]$, and for $(48,24)$ and every
$V\in[0.8035,0.8645]$, some base-centred monoclinic lattice has strictly lower energy than every FCC, BCT and SH lattice of covolume $V$.

**Theorem C (near (12,6)).** There is a neighbourhood $U$ of $(12,6)$ such that for every $(n,m)\in U$ and every $V\in[1.069,1.071]$ the minimizer is
unique and is BCT, neither FCC nor BCC. (This uses Theorem 1.1 and Lemma 5.5 of Luo and Wei, arXiv:2611.19696.)

*Earlier methods used.* The step in part 1 from one covolume to all smaller ones is the known ratio argument. It is in Bétermin, arXiv:2104.09795, Section 3.1 (two dimensions, all exponent pairs), and in eq. (1.9) of
arXiv:2611.19696 (three dimensions, $(12,6)$). What is new in part 1 is the value $1/\sqrt2$ for all steep pairs. The closest earlier use of the large-exponent contact-counting limit is Bétermin and Petrache, arXiv:1806.02233,
Proposition 5.6. There the density is free, and the minimizer is the lattice with the optimal kissing number. Here the covolume is fixed, which is what produces the other phases.

External inputs. Theorem A uses one: FCC is the unique minimizer of $Z_s(L)=\sum_{x\ne0}|x|^{-s}$ at fixed covolume for each $s>3$
(Luo and Wei, arXiv:2609.17356, Theorem 1.2). It is used only in part 1, to pass from $V=1/\sqrt2$ to smaller $V$. Theorem C uses the
two statements just named.

Letters $C,c>0$ denote constants that depend only on $\varepsilon,\tau_1$, and may change from line to line. They never depend on $n$, $m$ or $V$.

## 1. The potential

**Lemma 1.** Let $n>m\ge4$.

(a) For $s\ge0$: $e^{-ms}\le -f(s)\le(1+ms)e^{-ms}$. For $s<0$: $f(s)\ge e^{m|s|}(m|s|-1)$.

(b) For $s\ge0$: $f(s)+1\ge1-(1+ms)e^{-ms}$. For $s<0$: $f(s)+1\ge\frac12m^2s^2$. Hence $f(s)+1\ge c\min(1,m^2s^2)$ for all $s$.

(c) $f'(s)=\frac{mn}{d}e^{-ms}(1-e^{-ds})$. For $s\ge0$, $f'(s)\ge\frac m2e^{-ms}\min(1,ns)$. For $s<0$, $|f'(s)|\ge mn|s|$.

(d) $\dfrac{f''(s)}{mn}=e^{-ms}\Big(e^{-ds}-\dfrac md(1-e^{-ds})\Big)$. If $n|s|\le\frac14$ this lies in $[0.4,2.1]$. If $s\le0$ it is at least 1.

(e) For each $\sigma>0$ and $m\ge\max(4,1/\sigma)$, if $s\ge\sigma$ then $|f|,|f'|,|f''|\le 4m^3(1+s)e^{-ms}$.

*Proof.* Write $-f(s)=e^{-ms}\big(1+m\int_0^se^{-dr}dr\big)$, which is checked by integrating. For $s\ge0$ the integral lies in $[0,s]$. For $s<0$
it equals $-\int_0^{|s|}e^{dr}dr\le-|s|$. This gives (a) and the first part of (b). For $s<0$ put $x=m|s|$. Then
$e^x(x-1)+1=\sum_{k\ge2}\big(\frac1{(k-1)!}-\frac1{k!}\big)x^k\ge x^2/2$. The function $1-(1+x)e^{-x}$ is increasing, positive for $x>0$, and $\sim x^2/2$ at 0,
so it is at least $c\min(1,x^2)$.

(c) The formula is direct. Let $s\ge0$. Use $1-e^{-y}\ge\frac12\min(1,y)$. If $ds\ge1$ then $\frac nd(1-e^{-ds})\ge\frac12$. If $ds<1$ then
$\frac nd(1-e^{-ds})\ge\frac12ns$. For $s<0$, $e^{d|s|}-1\ge d|s|$ and $e^{m|s|}\ge1$.

(d) The formula is direct. Let $0\le s\le\frac1{4n}$. Then $ms,ds\le\frac14$ and $0\le\frac md(1-e^{-ds})\le ms\le\frac14$, so the value lies in
$[e^{-1/4}(e^{-1/4}-\frac14),1]\subset[0.4,1]$. For $s<0$ the second term is $+\frac md(e^{d|s|}-1)\ge0$, so the value is at least 1. If also $n|s|\le\frac14$,
then $\frac md(e^{d|s|}-1)\le m|s|\cdot\frac{e^{1/4}-1}{1/4}\le0.285$, and the value is at most $e^{1/4}(e^{1/4}+0.285)<2.1$.

(e) The bound on $f$ is (a). If $d\ge n/2$ then $f'\le2me^{-ms}$. If $d<n/2$ then $n<2m$ and $f'\le mns\,e^{-ms}\le2m^2se^{-ms}$. So
$f'\le2m^2(1+s)e^{-ms}$. By differentiation $f''=-mf'+mne^{-ns}$. The function $y\mapsto ye^{-ys}$ decreases for $y\ge1/s$, and $m\ge1/\sigma\ge1/s$, so
$ne^{-ns}\le me^{-ms}$. Hence $|f''|\le(2m^3+m^2)(1+s)e^{-ms}$. $\square$

## 2. Lattices with few contacts

Let $L$ be a three-dimensional lattice.

**Lemma 2 (obtuse superbase).** $L$ has vectors $v_0,v_1,v_2,v_3$ with $v_1,v_2,v_3$ a basis, $\sum v_i=0$, and $p_{ij}:=-v_i\cdot v_j\ge0$ for $i\ne j$.
Put $N_i=|v_i|^2$ and $N_{ij}=|v_i+v_j|^2$. Then $N_{01}+N_{02}+N_{03}=N_0+N_1+N_2+N_3$. If all nonzero vectors of $L$ have length at least 1, then every pair other
than the seven pairs $\pm v_i$, $\pm(v_0+v_j)$ has squared length at least 2.

*Proof.* Among all $(v_i)$ with sum 0 and three of them a basis take one with $\sum|v_i|^2$ minimal (it exists by discreteness). If $v_i\cdot v_j>0$, then
$(-v_i,v_j,v_k+v_i,v_l+v_i)$ also has sum 0 and generates $L$. Its sum of squares changes by $2v_i\cdot(v_k+v_l)+2|v_i|^2=-2v_i\cdot v_j<0$, a contradiction.
Since $|v_i|^2=\sum_{j\ne i}p_{ij}$, for $v=\sum n_iv_i$ with integers $n_i$ we get $|v|^2=\sum_{i<j}p_{ij}(n_i-n_j)^2$. Taking indicator vectors, $N_i$ is the sum of $p$
over edges leaving $\{i\}$ and $N_{ij}$ the sum over edges between $\{i,j\}$ and its complement. Each edge is counted twice on both sides of the identity.
Now $(n_i-n_j)^2\ge|n_i-n_j|=\sum_t|1_{n_i\ge t}-1_{n_j\ge t}|$. So $|v|^2$ is at least the sum of $|v_{S_t}|^2$ over the integers $t$ for which $S_t=\{i:n_i\ge t\}$ is
a nonempty proper subset, where $v_S=\sum_{i\in S}v_i$. If there is only one such $t$, then $v=v_{S_t}$ is one of the seven pairs. Otherwise there are at
least two terms, each at least 1. $\square$

From here on "min $\ge1$" means that all nonzero vectors have length at least 1. By Lemma 2 all contacts are among the seven pairs.

**The three families.**

- *Family T.* $L=\Gamma+\mathbb Zc$, where $\Gamma$ is the triangular lattice of side 1 in a plane and $c=(u,h)$ is a unit vector, $h>0$. Here $V=\frac{\sqrt3}2h\le\frac{\sqrt3}2$ and
  $|u|^2=1-\frac43V^2$.
- *Family B.* $L$ is generated by unit vectors $w_0,\dots,w_3$ with $\sum w_i=0$. Put $a=|w_0+w_1|^2$, $b=|w_0+w_2|^2$, $c=|w_0+w_3|^2$. Then
  $a+b+c=4$, the three sums are orthogonal (since $(w_0+w_1)\cdot(w_0+w_2)=\frac12(|w_0+w_1|^2+|w_0+w_2|^2-|w_1-w_2|^2)$ and
  $|w_1-w_2|^2=4-|w_1+w_2|^2=4-c=a+b$), and $L$ is the body-centred lattice with these orthogonal axes. So $V^2=abc/4$.
- *FCC* with min 1: $V=1/\sqrt2$, six contacts.

**Lemma 3.** Let $L$ have min $\ge1$ and exactly $K$ contacts.

(a) $K\le6$. If $K=6$ then $L$ is FCC with $V=1/\sqrt2$.

(b) If $K\ge5$ and $V>1/\sqrt2$, then $K=5$ and $L$ is in family B with one of $a,b,c$ equal to 1, say $a=1$, $b+c=3$, $bc=4V^2$. So $V\le3/4$, and $L$ is determined
by $V$. If $V<3/4$ then $1,b,c$ are distinct. If $V=3/4$ then $b=c=3/2$. We call this lattice $B_V$. The lattice $B_{3/4}$ is BCT.

(c) If $K\ge4$ and $V>1/\sqrt2$, then $L$ is in family T or in family B. In family B, $V^2\le16/27<3/4$.

(d) If $K\ge3$ and $V>\sqrt3/2$, then $K=3$ and either $L=\Gamma+\mathbb Zc$ with $\Gamma$ triangular of side 1, or $L$ has a basis of three unit vectors (and then $V\le1$).

*Proof.* Use the relation $N_{01}+N_{02}+N_{03}=N_0+\dots+N_3$ of Lemma 2. If all three $N_{0j}=1$ then $3=\sum N_i\ge4$, impossible. So at least one of the $N_{0j}$ exceeds 1 and $K\le6$.

(a) If $K=6$ then all $N_i=1$ and, up to labels, $N_{01}=N_{02}=1$, $N_{03}=2$. This is family B with $(a,b,c)=(1,1,2)$, so $V^2=1/2$, and it is FCC.

(b) Let $K=5$. Either all $N_i=1$ and one $N_{0j}=1$, which is family B with $a=1$. Or, up to labels, $N_0>1$, $N_1=N_2=N_3=1$ and $N_{01}=N_{02}=1$. (Exactly one
$N_{0j}$ exceeds 1 in this case, and relabelling permutes the $N_{0j}$.) Then $|v_2+v_3|=|v_1+v_3|=1$ give $v_2\cdot v_3=v_1\cdot v_3=-\frac12$. With $t=p_{12}\ge0$ the Gram determinant is
$V^2=\frac12-\frac t2-t^2\le\frac12$, which is excluded. In family B with $a=1$, $b,c\ge1$, $b+c=3$ we have $4V^2=bc\le\frac94$, with equality iff $b=c$. The numbers $b,c$ are the roots of $X^2-3X+4V^2$.
One of them is 1 only if $V^2=1/2$.

(c) Choose four contacts. By the first remark at most two are of the form $N_{0j}$.
If all $N_i=1$, this is family B.
If exactly one $N_i>1$, say $N_0$, then some $N_{0j}=1$, say $N_{01}=|v_2+v_3|^2=1$. So $v_2,v_3$ generate a triangular lattice of side 1, and $v_1$ is a unit vector
completing a basis. This is family T.
If two are not among the chosen contacts, say $N_0,N_1$, then $N_2=N_3=1$ and two of the $N_{0j}$ are 1. If $N_{01}=1$ and, say, $N_{02}=1$, then $v_2,v_3$ generate a triangular
lattice and $v_0+v_2$ completes a basis, which is family T (the case $N_{03}=1$ is the same). If $N_{02}=N_{03}=1$, then $v_2,\,-v_3,\,v_1+v_3,\,-(v_1+v_2)$ are unit vectors with sum 0 that generate $L$. This is family B.
At most two $N_i$ can be missing, since otherwise three $N_{0j}$ would be needed. In family B the arithmetic-geometric inequality gives $V^2\le\frac14(\frac43)^3=\frac{16}{27}$.

(d) $K\ge4$ is impossible by (c). Let the three contacts be $\pm a,\pm b,\pm c$. If they are independent, they span a sublattice of some index $k$ with $kV\le1$ by Hadamard, so $k=1$ as
$V>\sqrt3/2>1/2$. If they are coplanar, the six vectors have mutual angles at least $60^\circ$, because differences have length at least 1. So they form a regular hexagon, and generate a triangular lattice of side 1.
It is the whole intersection of $L$ with the plane, because a planar lattice with min $\ge1$ has area at least $\sqrt3/2$. $\square$

`verify.py` repeats this case analysis by exact computation over all 35, 21 and 7 patterns with four, five and six contacts.

**Lemma 4 (next length).**

(a) Let $3/4<V<\sqrt3/2$ and $D(V):=2-2|u|$ with $|u|=\sqrt{1-\frac43V^2}\in(0,\frac12)$. Among lattices of family T or B with covolume $V$ and min $\ge1$, the smallest squared length
among non-contacts is at least $D(V)>1$. Equality holds only for the lattice $T_V$ of family T in which $u=-|u|a$ for a unit vector $a\in\Gamma$. In $T_V$ only the pair
$\pm(c+a)$ has this length, and all other non-contact squared lengths are at least $2-|u|$.

(b) Let $\sqrt3/2<V\le1$ and let $L$ have min $\ge1$ and a basis of three unit vectors. Then all other vectors have squared length strictly above $\frac43V^2$.

*Proof.* (a) *Family T.* The remaining vectors are as follows. Planar ones have squared length at least 3. Vectors $kc+p$ with $|k|\ge2$ have squared length at least $4h^2>3$, as $h^2=\frac43V^2>\frac34$.
Vectors $\pm(c+p)$ with $|p|\ge\sqrt3$ have squared length at least $(\sqrt3-|u|)^2+h^2>\frac32+\frac34>2$. Vectors $\pm(c+p)$ with $|p|=1$ have squared length $|c|^2+1+2u\cdot p=2+2u\cdot p\ge2-2|u|$, with equality iff $p=-u/|u|$.
If $u=-|u|a$, the other five $p$ give at least $2-|u|$. The bound $2-|u|<2$ is below all the other values. All vectors $c+p$ have length at least 1 in $T_V$ since $|u|<\frac12$.
*Family B.* Here $V^2\le16/27$. The non-contact squared lengths include $a,b,c$ (all above 1, since otherwise $K=5$ and $V\le3/4$ by Lemma 3). Let $a$ be the smallest. Lemma 2 gives at least 2 for
all pairs outside the seven. So the smallest non-contact squared length is $a\le\frac43$. From $b+c=4-a$, $16V^2=4abc\le a(4-a)^2$. The function $\phi(x)=x(4-x)^2$ increases on $[0,\frac43]$. Put $D=D(V)$.
From $|u|=1-\frac D2$ and $V^2=\frac34(1-|u|^2)$, $16V^2=3D(4-D)$. So $16V^2-\phi(D)=D(4-D)(D-1)>0$, that is $\phi(D)<16V^2\le\phi(a)$. For $V^2\le16/27$ we have $|u|^2\ge\frac{17}{81}$, so $D<1.09<\frac43$.
Monotonicity gives $D<a$.

(b) Let $a,b,c$ be the unit basis and $v=ia+jb+kc$ another vector, not $\pm a,\pm b,\pm c$. Suppose $|v|^2\le\frac43V^2\le\frac43$. If, say, $|k|\ge2$, then $a,b,v$ span a sublattice of index $|k|$, so $2V\le|v|\le\sqrt{4/3}$ and $V\le0.578$, a contradiction. So $i,j,k\in\{-1,0,1\}$.
If exactly two are nonzero, say $v=a\pm b$, then with $y=|a\cdot b|$ and by monotonicity in the sign we have $|v|^2\ge2-2y\ge1$, so $y\le\frac12$. The Gram determinant is at most $1-y^2$, and so $y<\frac12$ as $V^2>\frac34$. Then
$2-2y-\frac43(1-y^2)=\frac43(1-y)(\frac12-y)>0$, a contradiction. If all three are nonzero we may change signs so that $v=a+b+c$. Put $D=|v|^2\le\frac43$. In an orthonormal basis of $\mathbb R^3$ whose first vector is $(1,1,1)/\sqrt3$, the Gram matrix of $a,b,c$ has
first diagonal entry $D/3$ and trace 3. By Hadamard for positive matrices and the arithmetic-geometric inequality, $V^2\le\frac D3\big(\frac{3-D/3}2\big)^2=\frac{D(9-D)^2}{108}$. So $\frac43V^2\le D\frac{(9-D)^2}{81}<D$, a contradiction. $\square$

**Lemma 5 (symmetry groups).** (a) For $V\in(1/\sqrt2,3/4)$ the group of $B_V$ has order 8. The group of $B_{3/4}$ has order 16. (b) For $V\in(3/4,\sqrt3/2)$ the group of $T_V$ has order 4. It is generated by $-1$ and the
reflection in the plane spanned by $a$ and $c$, and $T_V$ is base-centred monoclinic. (c) If lattices $L_k$ converge to $L$ (convergent bases), then for large $k$ the automorphism group of $L_k$, written as integer matrices in these bases, is contained in that of $L$.

*Proof.* (a) The contacts are the four pairs $\pm w_i$ and $\pm(w_0+w_1)$. The pair $\pm(w_0+w_1)$ is the only contact that lies in two triples of contacts with a signed relation $x+y+z=0$, because $w_i+w_j$ is a contact only for $\{i,j\}=\{0,1\},\{2,3\}$, and
$w_i-w_j$ has squared length $4-|w_i+w_j|^2\in\{3,4-b,4-c\}$, where $4-b=1+c>1$ and $4-c=1+b>1$. So an automorphism preserves the axis of $w_0+w_1$. It permutes the projections of the eight vectors $\pm w_i$ to the orthogonal plane. These are the corners of a rectangle with squared sides $b,c$.
The group of this rectangle has order 4 if $b\ne c$ and 8 if $b=c$. With the two choices of sign along the axis the order is at most 8 or 16. All these maps are automorphisms.

(b) The contacts are the hexagon in $\Gamma$ and $\pm c$. A plane other than that of $\Gamma$ contains at most one pair of $\Gamma$ of length 1, so at most two contacts. So an automorphism $g$ preserves the plane of $\Gamma$ and $gc=\pm c$. Replace $g$ by $-g$ if needed, so $gc=c$. By Lemma 4 the pair
$\pm(c+a)$ is the only one of its length, so $g(c+a)=\pm(c+a)$. The minus sign gives $ga=-2c-a$, which is not in the plane. So $ga=a$, and $g$ is the identity or the reflection in the plane of $a,c$. With $b\in\Gamma$ a unit vector and $a\cdot b=\frac12$, the reflection sends $b$ to $a-b$ and is an automorphism.
The vector $2b-a$ is orthogonal to $a$ and $c$, and $b=\frac12(a+(2b-a))$, so $L$ is the lattice $\langle a,c\rangle\oplus\mathbb Z(2b-a)$ with one centred face. This is the base-centred monoclinic type.

(c) Automorphisms of $L_k$ are integer matrices with entries bounded uniformly in $k$, because the Gram matrices converge to a positive definite one. So only finitely many matrices occur. A matrix that is not an automorphism of the limit Gram matrix is not one of nearby Gram matrices. $\square$

## 3. Localization of minimizers

**Lemma 6.** (a) For fixed $n>m>3$, $V>0$ a minimizer exists. (b) There are $M_0,C$ such that for $m\ge M_0$ every lattice with $E(L)\le0$ has shortest vector of length $\ell\ge\frac12$. If $m_k\to\infty$ and $E_k(L_k)\le0$, then $\liminf\ell(L_k)\ge1$.
(c) If $\ell(L)\ge\frac12$ and $\sigma>0$, then the pairs with $|x|\ge e^\sigma$ contribute to $E$ at least $-Ce^{-m\sigma/2}$ for $m\ge M_1(\sigma)$, with $C=C(\sigma)$.

*Proof.* A ball of radius $R$ contains at most $(1+2R/\ell)^3$ points of $L$. (c) By Lemma 1(a) the contribution is at least $-\sum(1+m\ln|x|)|x|^{-m}$. For $|x|\ge e^\sigma$ and large $m$,
$(1+m\ln|x|)|x|^{-m}\le C|x|^{-m/2-5}$, since $(1+my)e^{-my/2+5y}$ is bounded for $y\ge0$, $m\ge20$. Then $|x|^{-m/2-5}\le e^{-m\sigma/2}|x|^{-5}$, and $\sum|x|^{-5}$ over $|x|\ge1$ is bounded by the counting bound.
(b) Pairs with $|x|<1$ contribute at least $-1$ each and there are at most $(1+2/\ell)^3$ of them. Pairs with $|x|\ge1$ contribute at least $-C(1+\ell^{-3})$ in total (as in (c), for $m\ge20$). If $\ell\le1-\delta$, the shortest pair contributes at least $\ell^{-m}(m\delta-1)$ by Lemma 1(a).
So $E\ge\ell^{-m}(m\delta-1)-C(1+\ell^{-3})$ with another constant $C$, and this is positive for all $\ell\le1-\delta$ once $m\ge M(\delta)$. Take $\delta=\frac12$ for the first claim and any $\delta$ for the second.
(a) For fixed $n>m>3$ the same count gives $E\ge\ell^{-m}(m\ln(1/\ell)-1)-C_{m,n}(1+\ell^{-3})$ for $\ell<1$, which tends to $+\infty$ as $\ell\to0$. So a minimizing sequence at covolume $V$ has $\ell$ bounded below. It has a convergent subsequence by Mahler's theorem, and $E$ is continuous under convergence of bases by uniform absolute convergence. $\square$

**Lemma 7 (limits).** Let $m_k\to\infty$, $n_k>m_k$, and let $L_k$ be a minimizer at covolume $V_k$.

(a) If $V_k=1/\sqrt2$ for all $k$, then $L_k\to$ FCC.
(b) If $V_k\to V\in(1/\sqrt2,3/4)$, or $V_k=\frac34e^{\tau_k/n_k}$ with $0\le\tau_k\le\tau_0$, then $L_k\to B_V$ ($V=\frac34$ in the second case).
(c) If $V_k\to V\in(3/4,\sqrt3/2)$, then $L_k\to T_V$.
(d) If $\liminf V_k>\sqrt3/2$, then for large $k$ $L_k=\Gamma_k+\mathbb Z(u_k+h_ke)$, with $e$ a unit normal to the plane of $\Gamma_k$, and $\Gamma_k$ converges to the triangular lattice of side 1.

Convergence means along the full sequence, up to orthogonal maps and choice of bases.

*Proof.* It suffices to find a convergent subsequence of every subsequence. A test lattice gives $E_k(L_k)<0$ in all cases (see below), so $\liminf\ell(L_k)\ge1$ by Lemma 6. If $V_k$ is bounded, pass to a limit $L$ with min $\ge1$ and covolume $V$. If $L$ has $K$ contacts and the smallest non-contact length $e^{\sigma}$, $\sigma>0$, then for any $\sigma'<\sigma$
and $k$ large, $E_k(L_k)\ge-K-Ce^{-m_k\sigma'/2}$. Moreover, by Lemma 1(a) directly and the counting bound,
$$E_k(L_k)\ge-K-Cm_ke^{-(m_k-10)\sigma'}.\tag{1}$$
(a) The test lattice FCC has $E\le-6$, because its six contacts give $-6$ and all other terms are negative. So $K\ge6$ and $L$ is FCC.
(b) In the first case the test lattice $B_{V_k}$ has $E\le-5$, so $K\ge5$ and Lemma 3(b) applies. In the second case dilate $B_{3/4}$ by $e^{\tau_k/(3n_k)}$. By Lemma 1(d) and Taylor's formula each of the five short pairs has energy at most $-1+\frac{2.1}2mn\frac{\tau_k^2}{9n^2}\le-1+0.12\,\tau_0^2$. So $K\ge5$ again.
(c) The test lattice $T_{V_k}$ has four contacts, a pair at squared length $D(V_k)$, and all other terms negative, so
$$E_k(L_k)\le-4-D(V_k)^{-m_k/2}.\tag{2}$$
So $K\ge4$, and $K=4$ by Lemma 3(b). By Lemma 3(c) and Lemma 4(a), $L=T_V$ or $e^{2\sigma}>D(V)$. In the latter case choose $\sigma'<\sigma$ and then $k$ large with $e^{2\sigma'}>D(V_k)(1+c)$. Then (1) and (2) contradict each other.
(d) The test lattice is the SH lattice with planar side 1 and height $h_k=2V_k/\sqrt3>1$. It gives $E_k(L_k)\le-3-h_k^{-m_k}$.
*Bounded case.* Pass to a limit $L$, with $V>\sqrt3/2$. Then $K\ge3$. By Lemma 3(d) $L$ is as claimed or has a basis of unit vectors with $V\le1$. In the latter case Lemma 4(b) gives $e^{2\sigma}>\frac43V^2=\lim h_k^2$, and (1) contradicts the test energy.
*Unbounded case.* Let $V_k\to\infty$ along a subsequence. For each $\sigma>0$ the energy is at least $-\#\{\text{pairs with }|x|\le e^\sigma\}-o(1)$. So for large $k$ there are at least three pairs with length in $[1-o(1),1+o(1)]$. Three independent ones would give $V_k\le1+o(1)$. So all of them are coplanar. The planar lattice they generate has a limit with min $\ge1$ and three contacts, which is the
triangular lattice $\Gamma$ of side 1. It is the whole intersection with the plane by the area bound of Lemma 3(d), applied in the limit. $\square$

## 4. The one-well lemma

Near a limit lattice we use coordinates that include the logarithmic lengths $s_1,\dots,s_k$ of the pairs that are contacts in the limit. Then
$$E=\sum_{i=1}^kf(s_i)+T,$$
where $T$ is the sum over all other pairs.

**Lemma 8.** Let the coordinates be smooth functions of the Gram matrix with smooth inverse, on a compact set of Gram matrices on which all non-contact lengths are at least $e^{\sigma}$, $\sigma>0$. Then the $C^2$ norm of $T$ in these coordinates is at most $\eta:=Ce^{-cm}$, for $m\ge M$, uniformly in $n>m$.

*Proof.* On the compact set $|x|\ge c|z|$, where $z\in\mathbb Z^3$ is the coefficient vector. The first two derivatives of $\ln|x|$ in the Gram matrix are bounded uniformly in $z$, because $|x|^2=z^TGz$ is linear in $G$ and comparable to $|z|^2$. By Lemma 1(e) and the chain rule each term and its first two derivatives are at most
$Cm^3(1+s)e^{-ms}$ with $s=\ln|x|\ge\max(\sigma,\ln|z|-C)$. Sum over $z$ after writing $e^{-ms}\le e^{-(m-5)\sigma}e^{-5s}$. $\square$

**Lemma 9 (one well).** Let $\Phi(s)=\sum_{i=1}^kf(s_i)+T(s)$ on $|s_i|\le\sigma_0$ with $\|T\|_{C^2}\le\eta=Ce^{-cm}$. For $m\ge M$, uniformly in $n>m$:

(a) if $\Phi(s)\le\Phi(0)$, then $|s_i|\le\frac Cm\eta^{1/2}$ for all $i$. If moreover $s$ is a critical point, then $n|s_i|\le C\eta/m$ for all $i$.
(b) On the box $n|s_i|\le\frac1{8}$, $\Phi$ is strictly convex with Hessian at least $0.3\,mn$, and it has exactly one critical point. So $\Phi$ has at most one critical point with $\Phi(s)\le\Phi(0)$.

*Proof.* (a) $\sum(f(s_i)+1)\le T(0)-T(s)\le2\eta$ and Lemma 1(b) give the first claim. At a critical point $|f'(s_i)|\le\eta$. As $m|s_i|\le1$, Lemma 1(c) gives $\frac m{2e}\min(1,ns_i)\le\eta$ if $s_i\ge0$, and $mn|s_i|\le\eta$ if $s_i<0$. (b) Convexity is Lemma 1(d), since $\eta\ll mn$. On the faces $n|s_i|=\frac18$ Lemma 1(c) gives $|f'(s_i)|\ge cm>\eta$ with the outward sign. So the minimum
over the box is interior. $\square$

## 5. Theorem A, parts 2 and 1

**Part 2 (BCO).** Suppose the claim fails for some $\varepsilon$. Then there are $m_k\to\infty$, $n_k>m_k$ and $V_k\to V\in[1/\sqrt2+\varepsilon,3/4-\varepsilon]$ with two different minimizing classes or a minimizer that is not exactly BCO. By Lemma 7(b) all minimizers converge to $B_V$. Near $B_V$ use the coordinates $(s_0,\dots,s_3,s_4,V)$, the logarithmic lengths
of $v_0,\dots,v_3,v_0+v_1$ and the covolume. They are valid. Indeed $N_0,\dots,N_3,N_{01}$ and $N_{02}$ determine the $p_{ij}$ linearly and bijectively (by $N_{03}=\sum N_i-N_{01}-N_{02}$ and $2p_{ij}=N_i+N_j-N_{ij}$). At fixed contact lengths, along family B, $V^2=\frac14N_{02}(3-N_{02})$ has nonzero $N_{02}$-derivative as $N_{02}\ne N_{03}$. Lemma 9 at fixed $V_k$ applies. Here $\Phi(0)$ is the energy
of $B_{V_k}$, so every minimizer satisfies $\Phi\le\Phi(0)$ and is critical. So there is one minimizer in the chart, and hence one class.
Every automorphism of $B_{V}$ acts on the Gram matrices near that of $B_V$, preserves $E$ and $V$, and permutes the contacts. So it maps the minimizer to a minimizer in the chart, and fixes it. So the group of the minimizer contains that of $B_V$, and equals it by Lemma 5(c). It is BCO with axes near $1,\sqrt b,\sqrt c$, which are distinct. $\square$

**Part 1 (FCC).** *Step 1: $V=V_0:=1/\sqrt2$.* Suppose there are $m_k\to\infty$ and minimizers $L_k$ at $V_0$ that are not FCC. By Lemma 7(a) they converge to $F$ (FCC with min 1). The six contacts are $v_0,\dots,v_3,v_0+v_1,v_0+v_2$ in the labelling of Lemma 3(a), and their logarithmic lengths $s\in\mathbb R^6$ are coordinates on the Gram matrices near $F$. Let $\Sigma$ be the smooth hypersurface $\{V=V_0\}$ through $0$. It is smooth because $V$ changes under dilation.
The automorphism group of $F$ fixes $F$ and $T$ is invariant under it. So $dT(0)$ is a linear functional on symmetric matrices that is invariant under the cubic group, and so is a multiple of the trace, that is, of $d\ln V$. So $T$ restricted to $\Sigma$ has zero differential at 0, and $|T(s)-T(0)|\le C\eta|s|^2$ for $s\in\Sigma$ small. By Lemma 1(b), $\sum(f(s_i)+1)\ge c|s|^2$ for $|s|\le1$. So
$E(L_k)-E(F)\ge(c-C\eta)|s|^2>0$ for $s\ne0$, a contradiction. So there is $M$ such that for all $n>m\ge M$, FCC is the unique minimizer at $V_0$.

*Step 2: $V<V_0$.* This is the ratio argument of arXiv:2104.09795, Section 3.1, and arXiv:2611.19696, eq. (1.9). Let $L$ and $F$ now have covolume 1, $L$ not FCC, and $D_s=Z_s(L)-Z_s(F)$. By arXiv:2609.17356, Theorem 1.2, $D_m>0$. Step 1 says $mV_0^{-n/3}D_n>nV_0^{-m/3}D_m$, that is $D_n>\frac nmV_0^{(n-m)/3}D_m$. For $V<V_0$ the right side becomes smaller when $V_0$ is replaced by $V$. So $mV^{-n/3}D_n>nV^{-m/3}D_m$, which says $E(V^{1/3}L)>E(V^{1/3}F)$. $\square$

## 6. Theorem A, part 4 (mC)

As before take $m_k\to\infty$, $V_k\to V\in[3/4+\varepsilon,\sqrt3/2-\varepsilon]$ and minimizers $L_k\to T_V$ (Lemma 7(c)). We drop the index $k$. Let $a,b\in\Gamma$ be unit vectors of $T_V$ with $a\cdot b=\frac12$, and $c=(u,h)$ with $u=-|u|a$. A lattice near $T_V$ has a basis $(a,b,c)$ near this one. Use as coordinates the logarithmic lengths $s_1,s_2,s_3,s_4$ of $a$, $b$, $a-b$, $c$, the covolume, and the angle $\theta$ from $-a$ to $u$, where $u$ is the
projection of $c$ to the plane of $a,b$. They are valid: $s_1,s_2,s_3$ fix the planar lattice, then $V$ fixes $h$, then $s_4$ fixes $|u|$, which is near $\sqrt{1-\frac43V^2}>0$, and $\theta$ fixes the direction. At fixed covolume
$$E=\Phi(s,\theta)=\sum_{i=1}^4f(s_i)+T(s,\theta),\qquad T=f(\lambda)+R,\quad\lambda=\ln|c+a|,$$
where $R$ is the sum over the other pairs. By Lemma 8, $\|T\|_{C^2}\le\eta=Ce^{-cm}$. By Lemma 4(a) there is $\delta>0$ such that near $T_V$ the pairs in $R$ have $\ln|x|\ge\lambda(s,\theta)+2\delta$ for all $(s,\theta)$ in a fixed small chart. After shrinking the chart $\lambda$ varies by less than $\delta/2$. Let $\lambda_0$ be its value at $T_{V_k}$.
The proof of Lemma 8 then gives $\|R\|_{C^2}\le Cm^3e^{-m(\lambda_0+\delta)}$.

*Reduction to $\theta$.* The reflection $\rho$ in the plane of $a,c$ induces the basis change $(a,b,c)\mapsto(a,a-b,c)$. It preserves $E$, $V$, $\lambda$ and $R$, exchanges $s_2$ and $s_3$, and maps $\theta$ to $-\theta$. By the proof of Lemma 9(b), for each $\theta$ in the chart $\Phi(\cdot,\theta)$ has exactly one critical point $s(\theta)$ in the box $n|s_i|\le\frac18$. It is the minimum over the box. By the implicit function theorem
$|s'(\theta)|\le C\eta/(mn)$. By symmetry $s(-\theta)=\rho s(\theta)$. A global minimizer $(s^*,\theta^*)$ of $E$ in the chart satisfies $E(s^*,\theta^*)\le\Phi(0,\theta^*)$, since $(0,\theta^*)$ is a lattice of the same covolume. It is critical in $s$. So Lemma 9(a) puts $s^*$ in the box, and $s^*=s(\theta^*)$.

*Monotonicity.* Put $g(\theta)=\Phi(s(\theta),\theta)$. Then $g'(\theta)=\partial_\theta T(s(\theta),\theta)=f'(\lambda)\,\omega(\theta)+r(\theta)$ with $\omega(\theta)=(\partial_\theta\lambda)(s(\theta),\theta)$ and $r(\theta)=(\partial_\theta R)(s(\theta),\theta)$. Both $\omega$ and $r$ are odd by the symmetry.
At $s=0$, $e^{2\lambda}=2-2|u|\cos\theta$, so $\partial_\theta^2\lambda=|u|/D(V_k)\ge c$ at $\theta=0$. By continuity, in a small chart $\omega'(\theta)=\partial_\theta^2\lambda+\partial_s\partial_\theta\lambda\cdot s'(\theta)\ge c$. So $\omega(\theta)\ge c\theta$ for $\theta>0$. Also $|r'(\theta)|\le C\|R\|_{C^2}$, so $|r(\theta)|\le Cm^3e^{-m(\lambda_0+\delta)}\theta$.
Since $\lambda\ge c$, Lemma 1(c) gives $f'(\lambda)\ge\frac m2e^{-m\lambda}\min(1,n\lambda)\ge cme^{-m(\lambda_0+\delta/2)}$. So $g'(\theta)>0$ for $\theta>0$ in the chart and $m\ge M$, and $g'(\theta)<0$ for $\theta<0$. So $\theta^*=0$ and $s^*=s(0)$.

So the minimizer is unique as a class and is fixed by $\rho$. Its group contains $-1$ and $\rho$, and by Lemma 5(b),(c) it has order exactly 4. The description in Lemma 5(b) holds for it word for word ($b\mapsto a-b$, so $2b-a$ is orthogonal to $a$ and $c$). It is base-centred monoclinic. $\square$

## 7. Theorem A, part 3 (BCT just above 3/4)

Let $V=\frac34e^{\tau/n}$, $\tau_1\le\tau\le\tau_0=\frac1{100}$, and take $m_k\to\infty$ and minimizers $L_k\to B_{3/4}$ (Lemma 7(b)). Near $B_{3/4}$ the Gram matrix is given by $(s,w)$, where $s=(s_0,\dots,s_3,s_4)$ are the logarithmic lengths of $v_0,\dots,v_3,v_0+v_1$ and $w=N_{02}-N_{03}$. (As in Section 5, $N_{02}+N_{03}$ is known from $s$, so this is a valid chart.)
Put $\Lambda(s,w)=\ln(V/\frac34)$. Exchanging the labels 0 and 1 is a symmetry $\rho$. It exchanges $s_0,s_1$ and maps $w$ to $-w$. It preserves $E,\Lambda,T$.

*Expansion of $\Lambda$.* At $s=0$, $V^2=\frac14N_{02}N_{03}=\frac1{16}(9-w^2)$, so $\Lambda(0,w)=-\frac{w^2}{18}+O(w^4)$. The $s$-gradient at 0 is $(\frac23,\frac23,\frac23,\frac23,\frac13)$. Indeed, by the symmetries that permute the four $v_i$ transitively, the first four entries are equal, to $\alpha$ say. Let $\beta$ be the last one. Dilation gives $4\alpha+\beta=3$. In family B with $w=0$, $a$ free and $b=c=\frac{4-a}2$,
$V^2=\frac{a(4-a)^2}{16}$ and $\frac{d\ln V}{d\ln\sqrt a}=1-\frac{2a}{4-a}=\frac13$ at $a=1$, so $\beta=\frac13$. With $\ell(s)=\frac23(s_0+\dots+s_3)+\frac13s_4$,
$$\Lambda(s,w)=\ell(s)-\tfrac1{18}w^2+O(|s|^2+|s||w|+|w|^3).\tag{3}$$

*Rescaling.* Put $t=ns$ and $e(t)=\frac nm\big(f(t/n)+1\big)$. By Lemma 1, $e'(t)=f'(t/n)/m$ and $e''(t)=f''(t/n)/(mn)\in[0.4,2.1]$ for $|t|\le\frac14$. So $0.2t^2\le e(t)\le1.05t^2$ there. For $0\le t\le n/m$, integrating Lemma 1(c) gives $e(t)\ge\frac1{4e}\min(t^2,t)$. For $t<0$, $e(t)\ge\frac12t^2$.

*Step 1: localization.* Compare the minimizer $(s,w)$ with the dilation of $B_{3/4}$, which is $s_i=\frac\tau{3n}$, $w=0$. By $\rho$, $\partial_wT(0,0)=0$, so $|T(s,w)-T(\frac\tau{3n},..,0)|\le C\eta(w^2+|s|+\frac1n)$. Since $\Lambda=\tau/n\ge0$, (3) gives $w^2\le C|s|$. So
$$\sum_ie(t_i)\le5\cdot1.05\,\frac{\tau^2}9+C\frac nm\eta\Big(|s|+\frac1n\Big)\le0.6\,\tau_0^2+C\eta(1+|t|).\tag{4}$$
Here $n|s|=|t|$. First, multiplying by $m/n\le1$, $\sum(f(s_i)+1)\le0.6\tau_0^2+C\eta(1+|s|)<1-\frac2e$ for large $m$, so $ms_i\le1$ by Lemma 1(b), and the lower bounds for $e$ apply. Then (4) and $\frac1{4e}\ge\frac1{11}$ give $\min(t_i^2,|t_i|)\le7\tau_0^2$ for large $m$ (the term $C\eta|t|$ is absorbed by the left side when $|t|\ge1$). So $|t_i|\le2.7\,\tau_0<0.03$. From (3), $w^2\le C/n$.

*Step 2: fixed $w$.* Let $w^*$ be the $w$ of the minimizer and $|w|\le|w^*|\le Cn^{-1/2}$. Consider $S_w=\{t:|t_i|\le\frac14,\ \Lambda(t/n,w)=\tau/n\}$. By (3), $n\Lambda(t/n,w)=\ell(t)-\frac n{18}w^2+O(n^{-1/2})$, and the error is also $O(n^{-1/2})$ in $C^2$ as a function of $t$. So the constraint is $\ell(t)=\tau'+O(n^{-1/2})$ with $\tau'=\tau+\frac n{18}w^2$. At $w=w^*$ we have $\tau'\le3\cdot0.03+o(1)$, so
$\tau_1\le\tau'\le\frac1{10}$ for all these $w$, up to $o(1)$. Solve the constraint for $t_4$. The scaled energy $\Psi_w(t)=\sum e(t_i)+\frac nmT$ becomes a function of $(t_0,\dots,t_3)$ with Hessian at least $0.4-o(1)$ (the curvature of the constraint is $O(n^{-1/2})$ and the $T$ term is at most $\frac nm\eta n^{-2}$). So it is strictly convex, on an almost flat domain. A competitor with all $t_i$ equal to $\frac{\tau'}3+o(1)$
gives $\min\le5\cdot1.05\frac{\tau'^2}9+o(1)$. Subtracting $\frac nmT$ at a point of $S_w$ costs only $C\eta$, as $t$ is bounded. So the minimizer satisfies $0.2|t_i|^2\le0.59\tau'^2+o(1)$, so $|t_i|\le0.18<\frac14$. It is interior, so it is the unique critical point $t(w)$ of $\Psi_w$ on $S_w$ (two critical points in $S_w$ are joined by the segment in the coordinates $(t_0,\dots,t_3)$ with $|t_4|\le\frac14+o(1)$, where strict convexity still holds, since the estimate in the proof of Lemma 1(d) gives $e''\ge e^{-0.26}(e^{-0.26}-0.26)>0.35$ for $|t|\le0.26$).
It depends smoothly on $w$. The minimizer of $E$ is $(t(w^*)/n,w^*)$. By symmetry $t(-w)=\rho t(w)$.

*Step 3: the multiplier.* At $s(w)=t(w)/n$ there is $\mu$ with $f'(s_i)+\partial_iT=\mu\,\partial_i\Lambda$. Here $\partial_i\Lambda=\ell_i+o(1)$ with $\ell_i\in\{\frac13,\frac23\}$. As $\ell(t)\ge\tau_1-o(1)$, some $t_i\ge\frac{\tau_1}4$, so $f'(s_i)=me'(t_i)\ge0.1m\tau_1$. So $\mu\ge cm$, and $\mu\le Cm$.

*Step 4: $w^*=0$.* Put $g(w)=E(s(w),w)$ on $|w|\le|w^*|$. By the multiplier rule, as $\Lambda(s(w),w)$ is constant,
$$g'(w)=\partial_wT(s(w),w)-\mu(w)\,\partial_w\Lambda(s(w),w).$$
Differentiating the constraint and the critical equations, which have uniformly invertible linearization in the scaled variables, gives $|t'(w)|\le C(n|w|+1)\le C\sqrt n$. (The $w$-derivative of $n\Lambda(t/n,w)$ is $O(n|w|+1)$. The mixed derivatives $\frac nm\cdot\frac1n\partial_s\partial_wT$ and $\frac nm\cdot\frac\mu n\,\partial_s\partial_w\Lambda$ are $O(1)$.) So $|s'(w)|\le Cn^{-1/2}$. The function $\partial_wT(s(w),w)$ is odd in $w$ with derivative bounded by $C\eta$, so it is at most $C\eta|w|$.
The function $\partial_w\Lambda(s(w),w)$ is odd with derivative $\partial_w^2\Lambda+\partial_s\partial_w\Lambda\cdot s'(w)=-\frac19+O(n^{-1/2})$, so it equals $-(\frac19+o(1))w$. So for $w>0$, $g'(w)\ge cmw-C\eta w>0$, and similarly $g'(w)<0$ for $w<0$. If $w^*\ne0$ then $g(0)<g(w^*)$, and $g(0)$ is the energy of a lattice of covolume $V$, a contradiction. So $w^*=0$ and the minimizer is $(s(0),0)$. It is unique.

The full group of $B_{3/4}$, of order 16, acts on the Gram matrices near $B_{3/4}$ and preserves $E$ and $V$. So it fixes the unique minimizer. By Lemma 5(c) the group has order exactly 16. The lattice is body-centred with one axis near 1 and two equal axes near $\sqrt{3/2}$. It is BCT and neither FCC nor BCC. $\square$

*Constants used in this section.* `verify.py` recomputes them with interval arithmetic: $e''\in[0.4,2.1]$ for $|t|\le0.25$, $e''\ge0.35$ for $|t|\le0.26$, $5\cdot1.05/9<0.6$, $0.6\tau_0^2<1-2/e$, $\sqrt{4e\cdot0.6}\,\tau_0<0.027$, and $\sqrt{5.25/(9\cdot0.2)}/10<0.18$.
It also computes $g(w)$ in floating point for five pairs with $m\ge96$ and finds it increasing on a grid of $0\le w\le1.2/\sqrt n$. This is an illustration, not part of the proof.

## 8. Layers

Let $A_2$ be the triangular lattice of side 1 and $\mathcal G$ a small compact neighbourhood of it (planar lattices, up to rotation, with bases close to a standard basis). For $\Gamma\in\mathcal G$, $h>0$, $u\in\mathbb R^2$ put $W(u)=\sum_{p\in\Gamma}f\big(\frac12\ln(|p+u|^2+h^2)\big)$.

*Remark on large $V$.* The dependence of the energy on the layer shift falls below double precision already near $V=1.3$. So floating-point searches cannot confirm part 5 of Theorem A for large $V$. There it rests on the next lemma alone. `verify.py` tests the lemma with 60 digits at the layer distances of $V=1.3$ and $V=3$ in 12 cases.

**Lemma 10 (layer lemma).** For every $h_0>1$ there is $M$ such that for all $n>m\ge M$, all $h\ge h_0$ and all $\Gamma\in\mathcal G$, $W(u)>W(0)$ for every $u\notin\Gamma$.

*Proof.* Put $\alpha=\frac m2$, $\beta=\frac n2$, $\delta=\beta-\alpha$, $H=h^2\ge H_0=h_0^2$, and $\Delta(x)=\Delta(x,u)=\sum_{p\in\Gamma}\big(e^{-x|p|^2}-e^{-x|p+u|^2}\big)$. From $y^{-r}=\frac1{\Gamma(r)}\int_0^\infty e^{-xy}x^{r-1}dx$,
$$W(u)-W(0)=\frac n{(n-m)\Gamma(\alpha)}\,I,\qquad I=\int_0^\infty e^{-xH}x^{\alpha-1}\Big(1-\big(\tfrac x{x_*}\big)^{\delta}\Big)\Delta(x)\,dx,\qquad x_*^\delta=\frac{\Gamma(\beta+1)}{\Gamma(\alpha+1)}.$$

*Step 1: properties of $\Delta$.* By Poisson summation $\Delta(x)=\frac\pi{x|\Gamma|}\sum_{\xi\in\Gamma^*}e^{-\pi^2|\xi|^2/x}c_\xi$ with $c_\xi=1-\cos2\pi\xi\cdot u\ge0$. So $\Delta>0$ for $u\notin\Gamma$. *Claim:* there is an absolute $A\ge1$ with $x^{-A}\Delta(x)$ nonincreasing on $[\frac14,\infty)$, for all $\Gamma\in\mathcal G$ and all $u\notin\Gamma$.
Differentiating, $x\Delta'(x)\le\frac\pi{x|\Gamma|}\sum\frac{\pi^2|\xi|^2}xe^{-\pi^2|\xi|^2/x}c_\xi$. As $ye^{-y}\le e^{-y/2}$, the right side is at most $\frac\pi{x|\Gamma|}\sum e^{-\pi^2|\xi|^2/(2x)}c_\xi=2\Delta(2x)$. So it suffices to show $\Delta(2x)\le C\Delta(x)$ for $x\ge\frac14$, and then $A=\max(1,2C)$ works.

For $\frac14\le x\le X_0$: let $\xi_1,\xi_2$ be a reduced basis of $\Gamma^*$. From $1-\cos y=2\sin^2\frac y2$, $|\sin(y+z)|\le|\sin y|+|\sin z|$ and $|\sin ky|\le|k||\sin y|$, $c_{i\xi_1+j\xi_2}\le2i^2c_{\xi_1}+2j^2c_{\xi_2}$. So $\Delta(2x)\le C(X_0)(c_{\xi_1}+c_{\xi_2})$. The terms $\xi_1,\xi_2$ alone give $\Delta(x)\ge c(X_0)(c_{\xi_1}+c_{\xi_2})$.

For $x\ge X_0$: we may take $u$ in the closed Voronoi cell of $\Gamma$, so $|p+u|\ge|u|$ for all $p$. *Upper bound.* Pairing $p$ with $-p$, $e^{-x|p+u|^2}+e^{-x|p-u|^2}=2e^{-x(|p|^2+|u|^2)}\cosh(2xp\cdot u)\ge2e^{-x(|p|^2+|u|^2)}$. So $\Delta(x)\le(1-e^{-x|u|^2})\sum_pe^{-x|p|^2}\le2(1-e^{-x|u|^2})$ for $x\geq X_0$.
*Lower bound.* We show $\Delta(x)\ge\frac12(1-e^{-x|u|^2})$. If $|u|\ge\frac14$, then all $|p+u|\ge\frac14$, and $\sum_pe^{-x|p+u|^2}\le e^{-x/32}\sum_pe^{-x|p+u|^2/2}\le Ce^{-x/32}\le\frac12$. So $\Delta(x)\ge1-\frac12$. If $|u|\le\frac14$, the term $p=0$ gives $1-e^{-x|u|^2}$, and each pair $\pm p\ne0$ contributes
$2e^{-x|p|^2}\big(1-e^{-x|u|^2}\cosh(2xp\cdot u)\big)\ge2e^{-x|p|^2}\big(1-\cosh(2x|p||u|)\big)\ge-4x^2|p|^2|u|^2e^{-x|p|^2+2x|p||u|}$, using $\cosh y-1\le\frac{y^2}2e^{y}$. Since $|p|\ge0.9$ in $\mathcal G$, $2|p||u|\le\frac12|p|\le0.6|p|^2$. So the sum of these terms is at least $-Cx^2|u|^2e^{-0.3x}$. If $x|u|^2\le1$, then $1-e^{-x|u|^2}\ge\frac12x|u|^2$. If $x|u|^2>1$, then $1-e^{-x|u|^2}\ge\frac12$ and $x^2|u|^2\le x^2$.
In both cases the negative terms are at most half of $1-e^{-x|u|^2}$ for $x\ge X_0$, with $X_0$ absolute.
Finally $1-e^{-2y}\le2(1-e^{-y})$ gives $\Delta(2x)\le2(1-e^{-2x|u|^2})\le4(1-e^{-x|u|^2})\le8\Delta(x)$. This proves the claim.

*Step 2: single crossing.* We have $\ln x_*=\frac1\delta\int_\alpha^\beta\psi(y+1)dy$ with $\psi=(\ln\Gamma)'$, and $\ln y\le\psi(y+1)\le\ln(y+1)$. So $x_*\ge\alpha$. As $\ln$ is increasing, its mean over $[\alpha,\beta]$ is at least its mean over $[0,\beta]$, which is $\ln\beta-1$. So $x_*\ge\beta/e$. Also $x_*\le\beta+1$. For $\frac14\le x\le x_*$ the bracket in $I$ is nonnegative and
$\Delta(x)\ge(x/x_*)^A\Delta(x_*)$. For $x\ge x_*$ the bracket is nonpositive and $\Delta(x)\le(x/x_*)^A\Delta(x_*)$. On $(0,\frac14)$ the integrand is nonnegative. So
$$I\ge\Delta(x_*)x_*^{-A}J,\qquad J=\int_{1/4}^\infty e^{-xH}x^{\alpha+A-1}\Big(1-\big(\tfrac x{x_*}\big)^\delta\Big)dx.$$
We show $J>0$ for $m\ge M(h_0)$. Put $\bar\delta=\min(1,\delta)$.

*Step 3: $H_0\le H\le\alpha$.* Write $J=J_\infty-J_0$, with $J_\infty$ over $(0,\infty)$ and $J_0$ over $(0,\frac14)$. Then $J_\infty=\Gamma(\alpha+A)H^{-\alpha-A}(1-\mathcal R)$ with
$$\mathcal R=H^{-\delta}\exp\int_\alpha^\beta\big(\psi(y+A)-\psi(y+1)\big)dy\le\big(H^{-1}e^{(A-1)/\alpha}\big)^\delta\le H_0^{-\delta/2}$$
for large $\alpha$, as $\psi'(y+1)\le1/y$ and $\psi'$ is decreasing. So $1-\mathcal R\ge c\bar\delta$ with $c=c(H_0)>0$. For $J_0$ use $1-(x/x_*)^\delta\le\min(1,\delta\ln(x_*/x))$. If $\delta\le1$, then $x_*\le\alpha+2$ and $\ln(x_*/x)\le(\alpha+2)/x$. So in all cases the bracket is at most $\bar\delta(\alpha+2)/x$ on $(0,\frac14)$. With $\alpha'=\alpha+A-1\ge\alpha$,
$J_0\le\bar\delta(\alpha+2)\int_0^{1/4}e^{-xH}x^{\alpha'-1}dx=\bar\delta(\alpha+2)\Gamma(\alpha')H^{-\alpha'}\,\mathbb P(X\le\tfrac14)$, where $X$ is Gamma distributed with shape $\alpha'$ and rate $H$. Its mean is $\alpha'/H\ge1$. Chernoff's bound $\mathbb P(X\le\vartheta\,\mathbb EX)\le(\vartheta e^{1-\vartheta})^{\alpha'}$ for $\vartheta\leq 1$ gives $\mathbb P(X\le\frac14)\le(0.53)^{\alpha}$.
And $\Gamma(\alpha')H^{-\alpha'}=\Gamma(\alpha+A)H^{-\alpha-A}\cdot\frac H{\alpha'}\le\Gamma(\alpha+A)H^{-\alpha-A}$. So $J_0\le\bar\delta(\alpha+2)(0.53)^\alpha\Gamma(\alpha+A)H^{-\alpha-A}<J_\infty$ for large $\alpha$.

*Step 4: $H\ge\alpha$.* Drop the positive part of the integral over $[\frac12,x_*]$. On $[\frac14,\frac12]$ the bracket is at least $1-(2\alpha)^{-\delta}\ge1-e^{-\delta}\ge\frac12\bar\delta$. So the positive part is at least $\frac14e^{-H/2}4^{-(\alpha+A-1)}\cdot\frac12\bar\delta\ge\frac18\bar\delta e^{-H/2}4^{-\alpha-A}$. For the negative part put $x=x_*y$ and use $y^\delta-1\le\bar\delta y^{\delta+1}$ for $y\ge1$ (for $\delta\ge1$ this is clear, for $\delta<1$ use $y^\delta-1\le\delta y^\delta\ln y$)
and $y^{q}\le e^{q(y-1)}$ with $q=\beta+A$. Then
$$\int_{x_*}^\infty e^{-xH}x^{\alpha+A-1}\Big(\big(\tfrac x{x_*}\big)^\delta-1\Big)dx\le\bar\delta x_*^{\alpha+A}\int_1^\infty e^{-x_*Hy+q(y-1)}dy=\bar\delta\,\frac{x_*^{\alpha+A}e^{-x_*H}}{x_*H-q}\le\bar\delta x_*^{\alpha+A}e^{-x_*H},$$
because $x_*H\ge\frac{\beta\alpha}e\ge\beta+A+1$ for large $\alpha$. It remains to see $(x_*-\frac12)H>(\alpha+A)\ln(4x_*)+\ln8$. The left side is at least $\frac12x_*\alpha$ and $x_*\ge\alpha$. As $\ln(4x)/x$ is decreasing for $x\geq 1$, this holds for large $\alpha$. So $J>0$. $\square$

## 9. Theorem A, part 5 (SH)

Suppose the claim fails. Then there are $m_k\to\infty$, $V_k\ge\sqrt3/2+\varepsilon$ and minimizers $L_k$ that are not SH, or two different minimizing SH classes. By Lemma 7(d), $L_k=\Gamma_k+\mathbb Z(u_k+h_ke)$ with $\Gamma_k\to A_2$. As $|\Gamma_k|\to\sqrt3/2$, $h_k=V_k/|\Gamma_k|\ge h_0$ for large $k$, for some $h_0>1$ that depends only on $\varepsilon$.

*Zero shift.* The energy is the planar part, which does not depend on $u$, plus $\sum_{j\ge1}W_j(ju_k)$, where $W_j$ is the function $W$ of Lemma 10 with height $jh_k\ge h_0$. By Lemma 10 each term is at least $W_j(0)$, and the term $j=1$ is strictly larger unless $u_k\in\Gamma_k$. So $L_k=\Gamma_k\oplus\mathbb Zh_ke$.

*Planar shape.* Let $s=(s_1,s_2,s_3)$ be the logarithmic lengths of the three short pairs of $\Gamma$. They are coordinates for planar lattices near $A_2$. At covolume $V$ the energy of $\Gamma\oplus\mathbb Z\frac V{|\Gamma|}e$ is $\sum_{i=1}^3f(s_i)+T_V(s)$, where $T_V$ is the sum over the other planar pairs and over all pairs $\pm(p,jh)$, $j\ge1$, $h=V/|\Gamma|\ge h_0$. The squared lengths are $|p|^2+j^2h^2$. Their logarithms have first
and second derivatives in $s$ bounded uniformly in $p,j,V$, because $h^2=V^2/|\Gamma|^2$ has relative derivatives bounded uniformly in $V$. They are at least $2\sigma$ for a $\sigma=\sigma(h_0)>0$. The sums $\sum_{p,j}(|p|^2+j^2h^2)^{-5/2}$ are bounded uniformly for $h\ge h_0$. So the proof of Lemma 8 gives $\|T_V\|_{C^2}\le\eta=Ce^{-cm}$ uniformly in $V$. The minimizer is critical and has energy at most that of $s=0$ (the SH lattice of planar side 1).
Lemma 9 gives a unique minimizer $s$. The energy is a symmetric function of $s_1,s_2,s_3$, because a planar lattice is determined up to isometry by the three lengths in any order. So $s_1=s_2=s_3$ and $\Gamma_k$ is triangular. So $L_k$ is SH and unique, a contradiction. $\square$

This completes Theorem A. The covolume ranges in parts 1 to 5 are ordered as listed, since $\frac34e^{\tau/n}\in(\frac34,\frac34+\varepsilon)$ for large $n$.

## 10. Theorem B

Let $n=2m$, $p=m/2\in\{6,12\}$. For a lattice of covolume 1 with squared lengths $z$, the lattice scaled to covolume $V$ has $E/W=\sum_{\text{pairs}}(Wz^{-2p}-2z^{-p})$ with $W=V^{-m/3}$. For two fixed covolume-one shapes $L',L$ the difference $\frac1W(E(L)-E(L'))$ is an affine function of $W$. So if it is positive at both ends of a $V$-interval, it is positive on the whole interval.

`certificate.json` lists consecutive $V$-intervals that cover the ranges of Theorem B. For each one it gives one rational Gram matrix of the form
$$\begin{pmatrix}a&a/2&x\\a/2&b&x/2\\x&x/2&c\end{pmatrix}.$$
The third basis vector is then orthogonal to $2v_2-v_1$, as is $v_1$. So the lattice is invariant under the reflection $v_2\mapsto v_1-v_2$, and it is base-centred monoclinic (possibly with more symmetry, which does not matter for the inequality). For each row `verify.py` checks the following at both endpoint values of $W$.

1. *Upper bound for the test lattice.* The sum over coefficient vectors in $[-4,4]^3$ is computed in exact rational arithmetic ($z^{-p}=q^{-p}\det^{p/3}$ is rational). The matrix minus $\frac14I$ is positive definite (exact minors). So the omitted vectors have $q\ge\frac{25}4$, and this makes each omitted term negative (exact check).
2. *Compact parameter range.* Let $\ell$ be the shortest length at covolume $V$. The number of lattice points with $|x|\le R\ell$ is at most $(2R+1)^3$, so $\sum_{x\ne0}(|x|/\ell)^{-m}\le c_0:=m\int_1^\infty((2R+1)^3-1)R^{-m-1}dR=m\big(\frac8{m-3}+\frac{12}{m-2}+\frac6{m-1}\big)$. So $E\ge\ell^{-2m}-c_0\ell^{-m}$. This is positive when $\ell^2<c_0^{-2/m}$. The test energy is negative. So only lattices with $\ell^2\ge c_0^{-2/m}$ matter. The vectors
   $(2,0,0)$, $(0,1,1)$ for BCT and $(1,0,0)$, $(0,0,1)$ for SH then bound the family parameter $T$ from both sides (exact rational tests).
3. *Lower bound for the families.* In both families $z=\kappa(\alpha T^{2/3}+\beta T^{-1/3})$ with integers $\alpha,\beta\ge0$ that depend on the vector. As a function of $T$ this has at most one critical point, a minimum at $T=\beta/(2\alpha)$. So the range of $z$ on a box $[T_1,T_2]$ is known exactly. The function $Wy^2-2y$ is convex with minimum at $y=1/W$, so its minimum over the range of $y=z^{-p}$ is explicit. Terms with a coefficient above 14 are bounded below by
   $-26\,\mu^{-p}14^{3-2p}/(2p-3)$ with $z\ge\mu k^2$ for largest coefficient $k$. This uses that there are $24k^2+2\le26k^2$ vectors with largest coefficient $k$, and $\sum_{k>14}k^{2-2p}\le14^{3-2p}/(2p-3)$. For BCT, $\mu=\kappa\min(T_1^{2/3},T_2^{-1/3})$. For SH the second entry is multiplied by $\frac34$, from $j^2+jk+k^2\ge\frac34\max(j,k)^2$.
   Boxes are halved until the lower bound beats the upper bound of item 1.

*Arithmetic.* Items 1 and 2 are exact rational computations. Item 3 is outward-rounded interval arithmetic in binary64. With $T=r^3$ we have $z=\kappa(\alpha r^2+\beta/r)$ with $\kappa^3=\frac14$ (BCT) or $\frac43$ (SH). As 3 divides $p$, $\kappa^{-p}$ is rational. So only the operations
$+,-,\times,/$ occur, which IEEE arithmetic rounds correctly, and each one is followed by a step to the next float in the safe direction. No float powers, roots or logarithms are used. At the interior critical point $(\alpha r^2+\beta/r)^3\ge\frac{27}4\alpha\beta^2$ gives a rational bound. The final sums use
the standard error bound for floating-point summation in any order, with a spare factor. Constants are converted with exact comparison. So the result relies on correct IEEE basic operations and correct code, and on no rounding margin chosen by hand. FCC is the BCT parameter $T=1$. $\square$

## 11. Theorem C

For covolume-one lattices write $\Phi^{n,m}_V(L)$ for the energy at covolume $V$, up to the positive factor used by Luo and Wei. Let $J=[1.069,1.071]$. For $V\in J$, $2V^2\in[2.267,2.316]$. Also $J$ lies between their thresholds $V_{FT}<1.06483$ and $V_{TH}>1.07599$. Their Theorem 1.1 says that at $(12,6)$ and $V\in J$ the unique minimizer is a BCT lattice $L_{X(V)}$. Item (i) after it says that $X(V)$ is the only critical point of the BCT family in $0.23<X<0.307$.
Their Lemma 5.5 uses the chart $\Lambda(S)=\det(I+S)^{-1/6}(I+S)^{1/2}L_{0.298}$ for traceless symmetric $S$. It says that $\Phi^{12,6}_V$ is strictly convex on the closed ball $\|S\|_F\le0.019$, with second derivatives at least $\frac1{400}$. Its only critical point there is $S_V=\operatorname{diag}(2u_V,-u_V,-u_V)$ with $|u_V|<\frac1{200}$.
The lattice $\Lambda(S_V)$ is $L_X$ with $X=0.298\frac{1+2u_V}{1-u_V}\in(0.293,0.303)$. It is critical in the BCT family. So $X=X(V)$, and $\Lambda(S_V)$ is the global minimizer. Since $\sqrt6/200<0.0123$, $S_V$ is interior.

Suppose the theorem fails. Then there are $(n_k,m_k)\to(12,6)$, $V_k\to V\in J$ and minimizers $L_k$ that are not unique, or are not BCT, or are FCC or BCC. The bound in the proof of Lemma 6(a) is uniform for $(n,m)$ near $(12,6)$ and $V\in J$. So the $L_k$ have shortest length bounded below, and a subsequence converges. By continuity of the energy in $(n,m,V,L)$ the limit is a minimizer at $(12,6,V)$, so it is $\Lambda(S_V)$.
By polar decomposition, lattices near $\Lambda(S_V)$ are, up to isometry, $\Lambda(S)$ with $S$ near $S_V$. The energy is a smooth function of $(n,m,V,S)$. So for large $k$ it is strictly convex on the ball. So $L_k=\Lambda(S_k)$ with $S_k$ the only critical point in the interior of the ball. The group of order 16 that fixes $L_{0.298}$ acts by $S\mapsto RSR^T$. It preserves the ball and the energy. So it fixes $S_k$, and $S_k=\operatorname{diag}(2u,-u,-u)$. So $L_k$ is BCT. As $\|S_k\|_F\le0.019$, $|u|<0.0078$ and
$X\in(0.29,0.31)$, so it is neither FCC ($X=1$) nor BCC ($X=\frac12$). It is unique. This is a contradiction. $\square$

## 12. What stays open

- Theorem A gives no numerical value of $M$. Inside the three windows near $1/\sqrt2$, $3/4$, $\sqrt3/2$ (outside the BCT range of part 3) it does not say how many transitions occur, nor their exact covolumes.
- Theorem B does not identify the global minimizer at $(24,12)$ or $(48,24)$. A floating-point search suggests that it is monoclinic there, and that $(24,12)$ has the sequence FCC, BCT, mC, SH.
- For general moderate pairs the diagram is open. Floating-point data within the FCC, BCT, SH families suggest a direct FCC to SH transition for soft pairs such as $(8,4)$.
