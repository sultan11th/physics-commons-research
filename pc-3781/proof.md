# Equal spacing of the cross tower with exponential tails: full proofs

## 0. Setting, statement, and what stays open

The torus is $`\Lambda=(\mathbb Z/L)^2`$. The tile at $`c`$ is $`T_c=\{c,c\pm e_1,c\pm e_2\}`$. A **packing** is a set $`P`$ of centres with pairwise
disjoint tiles. Two tiles are disjoint exactly when the $`\ell^1`$ distance of the centres is at least 3. Write $`occ(P)`$ for the covered set,
$`U(P)=\Lambda\setminus occ(P)`$ for the vacancies, $`A_p`$ for the number of packings with $`p`$ tiles, $`V_p=L^2-5p`$ for their number of vacancies,
and $`p_{max}`$ for the largest $`p`$ with $`A_p\gt 0`$. Deleting tiles shows that $`A_p\gt 0`$ for all $`0\le p\le p_{max}`$. Let

```math
\Psi_p=\frac{(Q^+)^p|0\rangle}{p!}=\sum_{|P|=p}|occ(P)\rangle ,\qquad W_p=\|\Psi_p\|^2 .
```

The coefficients are nonnegative integers, so $`\Psi_p\neq0`$ exactly for $`p\le p_{max}`$.

The Hamiltonian is $`H=\sum_X h_X`$, a Hermitian sum over subsets of $`\Lambda`$, with
$`\sup_i\sum_{X\ni i}e^{\mu\,diam X}\|h_X\|\le J`$. The diameter is taken in the $`\ell^\infty`$ torus metric. Any larger metric, such as the graph
distance, makes the hypothesis stronger, so the results hold for it as well. All $`\Psi_p`$ are exact eigenvectors, $`H\Psi_p=E_p\Psi_p`$.
The gaps are $`G_p=E_{p+1}-E_p`$ for $`0\le p\lt p_{max}`$. Norms of $`h_X`$ are operator norms. Inequalities between levels are for a fixed $`L`$.

Letters $`C,C_0,C_1,\dots`$ denote absolute constants. They are not optimised. The threshold $`L_0`$ is finite but far from practical sizes.

**Theorem A.** There is an absolute constant $`C_0`$. For every $`\mu\gt 0`$ there are $`L_0,K,c\gt 0`$ that depend only on $`\mu`$, with
$`K\le C(1+\mu^{-2})`$, such that for every $`L\ge L_0`$ there is a set $`S=S(L,\mu)\subset\{p:\ p_{max}-C_0L/\log L\le p\lt p_{max}\}`$ with $`|S|\le K`$
and the following property. For every $`H`$ as above,

```math
|G_p-G_0|\le J e^{-cL}\qquad\text{for all } 0\le p\lt p_{max},\ p\notin S .
```

Moreover $`S`$ may be taken empty if (i) $`5`$ divides $`L`$, or (ii) $`\mu\ge12`$, or (iii) $`L\equiv1\pmod5`$ and $`\mu\ge6`$.

**Consequences.**
1. For every $`\mu\gt 0`$: $`\max_{p\le p_{max}-C_0L/\log L}|E_p-E_0-p(E_1-E_0)|\le L^2Je^{-cL}`$, with $`C_0`$ independent of $`\mu`$.
2. In the cases (i), (ii), (iii) the same bound holds for **all** $`p\le p_{max}`$. This is the complete statement asked for, in these cases.
3. In all cases $`p\mapsto E_p`$ is affine up to $`L^2Je^{-cL}`$, apart from at most $`K(\mu)`$ possible jumps at levels that do not depend on $`H`$.

**Theorem B (reduction to counting).** Let $`\kappa_L=\frac1L\max_{0\le q\lt p_{max}}\log^+(A_q/A_{q+1})`$. If $`\mu\gt 2\limsup_{L}\kappa_L`$, where the
limsup is over a given sequence of $`L`$, then $`\max_p|E_p-E_0-p(E_1-E_0)|\to0`$ along this sequence, over all $`p\le p_{max}`$.
In particular $`\kappa_L\to0`$ would give the complete statement for every $`\mu\gt 0`$.

**Open.** For $`L\not\equiv0\pmod 5`$ and $`\mu\lt 12`$ ($`\mu\lt 6`$ if $`L\equiv1`$) I do not prove that $`S`$ is empty. By Theorem B it would be enough to show
$`\log(A_q/A_{q+1})=o(L)`$ for the last $`C_0L/\log L`$ levels.

## 1. Multiplicity

**Lemma 1** (public issue 7460, reproduced with proof). For a given set $`O\subset\Lambda`$ at most $`2^{24}`$ packings have $`occ(P)=O`$. Hence
$`A_p\le W_p\le 2^{24}A_p`$. Moreover the difference $`z=1_P-1_{P'}`$ of two packings with the same covered set is a combination of characters
$`(m,n)\mapsto x^my^n`$ with at most 12 different values of $`x`$.

*Proof.* Let $`X,Y`$ be the unit shifts and $`F=1+X+X^{-1}+Y+Y^{-1}`$. Then $`Fz=0`$ and $`z`$ has entries in $`\{0,\pm1\}`$. Modulo 7 the Frobenius
identity gives $`F^7=1+X^7+X^{-7}+Y^7+Y^{-7}`$. So $`(1+X^7+X^{-7}+Y^7+Y^{-7})z\equiv0\pmod 7`$. The entries on the left have modulus at most 5, so this
vector is zero over the integers. Expand $`z`$ in characters of the torus. Each character that occurs has, with $`s=x+x^{-1}`$ and $`t=y+y^{-1}`$,
$`1+s+t=0`$ and $`1+D_7(s)+D_7(t)=0`$, where $`D_7(s)=s^7-7s^5+14s^3-7s`$ satisfies $`D_7(x+x^{-1})=x^7+x^{-7}`$. Insert $`t=-1-s`$. The polynomial
$`1+D_7(s)+D_7(-1-s)`$ has degree 6 and leading coefficient $`-7`$. So there are at most 6 values of $`s`$, at most 12 of $`x`$, and at most 24
pairs $`(x,y)`$. All such $`z`$ lie in one space $`Z`$ of dimension at most 24. Choose at most 24 coordinates that are jointly injective on $`Z`$. A
packing with covered set $`O`$ is determined by its 0/1 values at these coordinates, because two packings that agree there differ by an element of $`Z`$
that vanishes there. This gives $`2^{24}`$. Finally $`W_p=\sum_O m(O)^2`$ and $`A_p=\sum_Om(O)`$ with $`1\le m(O)\le2^{24}`$ on the support. $`\square`$

## 2. The swap identity and the second difference

Let $`D_x`$ be the $`\ell^1`$ ball of radius 2 around $`x`$ (13 sites). For $`\omega\subset D_x`$ let $`\langle\omega|`$ be the partial bra on $`D_x`$ that selects the
occupation pattern $`\omega`$.

**Lemma 2 (swap).** Let $`x\in\omega\subset D_x`$ and $`\phi_0=\sum_{j\in T_x,\,T_j\subset\omega}\langle\omega\setminus T_j|`$, $`\phi_1=\langle\omega|`$. Then
$`\phi_1\Psi_{p+1}=\phi_0\Psi_p`$ for all $`p\ge0`$, as vectors on $`\Lambda\setminus D_x`$. Also $`\|\phi_1\|=1`$ and $`\|\phi_0\|\le\sqrt5`$.

*Proof.* The coefficient at $`\zeta\subset\Lambda\setminus D_x`$ on the left is the number of packings $`P`$ with $`|P|=p+1`$ and $`occ(P)=\omega\cup\zeta`$. Such a $`P`$
covers $`x`$, so exactly one centre $`j\in P`$ lies in $`T_x`$. Its tile lies in $`D_x`$, hence $`T_j\subset\omega`$. Then $`P\setminus\{j\}`$ has $`p`$ tiles and covers
$`(\omega\setminus T_j)\cup\zeta`$. Conversely, adding such a $`j`$ to a packing of this kind gives a packing $`P`$. This is a bijection onto the pairs counted on the
right. The patterns $`\omega\setminus T_j`$ are different for different $`j`$, which gives the norm. $`\square`$

For disjoint $`D_x,D_y`$ the identity may be used on both patches, in any order.

**Lemma 3.** Let $`x,y`$ have $`\ell^\infty`$ distance $`d\ge5`$, let $`p+2\le p_{max}`$, and let $`B`$ be the number of packings of size $`p+2`$ that cover
both $`x`$ and $`y`$. If $`B\gt 0`$, then

```math
|E_{p+2}-2E_{p+1}+E_p|\le 137\,J e^{-\mu(d-4)}\,2^{24}\Big(\frac{\max(A_p,A_{p+1},A_{p+2})}{B}\Big)^{1/2}.
```

*Proof.* There are $`2^{12}`$ patterns on $`D_x`$ that contain $`x`$, and the same for $`y`$. So some pair $`(\omega,\omega')`$ is realised by at least $`2^{-24}B`$ of the
packings. Let $`\phi_a,\phi'_b`$ be the functionals of Lemma 2 for these patterns and $`w=\phi_1\phi'_1\Psi_{p+2}`$. By Lemma 2,
$`w=\phi_a\phi'_b\Psi_{p+a+b}`$ for all $`a,b\in\{0,1\}`$. The entries of $`w`$ are nonnegative integers with sum at least $`2^{-24}B`$, so $`\|w\|^2\ge2^{-24}B`$.
Put $`\beta_{ab}=\phi_a\otimes\phi'_b\otimes\langle w|/\|w\|`$. Then $`\beta_{ab}\Psi_{p+a+b}=\|w\|`$ and $`\beta_{ab}H\Psi_{p+a+b}=E_{p+a+b}\|w\|`$. Therefore

```math
\|w\|(E_{p+2}-2E_{p+1}+E_p)=\sum_X\sum_{a,b}(-1)^{a+b}\beta_{ab}h_X\Psi_{p+a+b}.
```

Let $`X\cap D_x=\emptyset`$. Then $`\phi_a`$ commutes with $`h_X`$, and $`\phi_a\Psi_{p+a+b}`$ does not depend on $`a`$ by Lemma 2. So the sum over $`a`$ is zero. The same holds
if $`X\cap D_y=\emptyset`$. A set $`X`$ that meets both patches has diameter at least $`d-4`$. The sum of $`\|h_X\|`$ over these sets is at most
$`13Je^{-\mu(d-4)}`$. Each such term is at most $`\|h_X\|\sum_{ab}\|\phi_a\|\|\phi'_b\|\max_q\|\Psi_q\|`$, and $`\sum_{ab}\|\phi_a\|\|\phi_b'\|\le(1+\sqrt5)^2\lt 10.5`$.
By Lemma 1, $`\|\Psi_q\|\le2^{12}A_q^{1/2}`$. Since $`13\cdot10.5\lt 137`$, the claim follows. $`\square`$

**Lemma 4 (two far covered sites).** Let $`L\ge40`$ and $`2\le p'\le p_{max}`$.
(a) If $`V_{p'}\le L^2/4`$, there are $`x,y`$ at $`\ell^\infty`$ distance $`\lfloor L/2\rfloor`$ with $`B\ge A_{p'}/2`$.
(b) In all cases there are $`x,y`$ at $`\ell^\infty`$ distance at least $`\lfloor L/4\rfloor`$ with $`B\ge A_{p'}/(2L^{8})`$.

*Proof.* (a) Put $`a=(\lfloor L/2\rfloor,0)`$. For one packing, at most $`2V_{p'}\le L^2/2`$ sites $`x`$ have $`x`$ or $`x+a`$ vacant. Average over $`x`$.
(b) Call $`P`$ good if two covered sites have distance at least $`\lfloor L/4\rfloor`$. Let $`P`$ be bad. Fix an order of $`\Lambda`$. Let $`c`$ be the last
centre and $`x_0`$ the first one. All covered sites are at distance less than $`\lfloor L/4\rfloor`$ from $`x_0`$. Replace the tile at $`c`$ by the tile at
$`c'=x_0+(\lfloor L/2\rfloor,\lfloor L/2\rfloor)`$. This tile is at distance at least $`\lfloor L/2\rfloor-1\gt \lfloor L/4\rfloor`$ from $`x_0`$ and it is disjoint from the
other tiles, which are at distance less than $`\lfloor L/4\rfloor`$ from $`x_0`$. The result is good. It and the pair $`(c,c')`$ determine $`P`$. So
$`A_{p'}\le(1+L^4)\cdot\#good\le2L^4\,\#good`$. There are at most $`L^4`$ pairs $`(x,y)`$, and one of them is covered by at least $`L^{-4}\#good`$ packings. $`\square`$

**Proposition 5.** For $`L\ge40`$ and $`0\le p\le p_{max}-2`$,

```math
|G_{p+1}-G_p|\le C J L^4e^{-\mu(d_p-5)}\max_{q\in\{p,p+1,p+2\}}(A_q/A_{p+2})^{1/2},
```

with $`d_p=L/2`$ if $`V_{p+2}\le L^2/4`$ and $`d_p=L/4`$ otherwise.

*Proof.* Combine Lemmas 3 and 4 with $`p'=p+2`$. Note $`\lfloor L/2\rfloor-4\ge L/2-5`$ and $`\lfloor L/4\rfloor-4\geq L/4-5`$. $`\square`$

So only ratios of counts at neighbouring levels matter. Large positive values of $`\log(A_q/A_{q+1})`$ are the only obstacle.

## 3. Ratios of counts away from close packing

**Lemma 6.** For every $`\varepsilon\in(0,1]`$ there is $`C(\varepsilon)`$ such that $`V_q\ge\varepsilon L^2`$ and $`L\ge L_0(\varepsilon)`$ imply $`q\lt p_{max}`$ and $`A_q\le C(\varepsilon)L^2A_{q+1}`$.

*Proof.* Let $`r=\lceil30/\varepsilon\rceil`$. By averaging, for each packing $`P`$ of size $`q`$ some $`r\times r`$ square $`\Sigma`$ has at least $`\varepsilon r^2`$ vacancies. Delete all
tiles that meet $`\Sigma`$. Tiles contained in $`\Sigma`$ use 5 covered sites of $`\Sigma`$ each. Each other tile that meets $`\Sigma`$ covers a boundary site of $`\Sigma`$, so there are at
most $`4r`$ of them. The number of deleted tiles is $`\delta\le(r^2-\varepsilon r^2)/5+4r`$. The tiles with centres in the inner $`(r-2)\times(r-2)`$ square with
$`u+2v`$ in the best class mod 5 are disjoint, contained in $`\Sigma`$, and at least $`(r-2)^2/5\geq r^2/5-4r/5`$ in number. Now
$`\varepsilon r^2/5-24r/5\ge 1`$, since $`\varepsilon r\ge30`$ gives $`\varepsilon r^2/5\ge6r`$. So we can insert exactly $`\delta+1`$ of them, the first ones in a fixed order. The result has $`q+1`$ tiles. The square and the set of deleted centres, which
lies in the square of side $`r+2`$, determine $`P`$. So the map is at most $`L^22^{(r+2)^2}`$ to one. $`\square`$

## 4. Rigidity, clusters and refilling

Let $`\Lambda_n=[-n,n]^2`$. A **phase** $`\psi`$ is one of the ten lattices $`\{(u,v):u+2v\equiv c\}`$, $`\{(u,v):u-2v\equiv c\}`$ modulo 5. Each phase is a
perfect tiling of $`\mathbb Z^2`$ by tiles.

**Lemma 7 (rigidity).** If a packing $`P`$ of $`\mathbb Z^2`$ covers $`z+\Lambda_2`$, then $`P\cap(z+\Lambda_2)=\psi\cap(z+\Lambda_2)`$ for exactly one phase $`\psi=\psi(z)`$. If
$`z,z'`$ are neighbours ($`|z-z'|_1=1`$) and both $`z+\Lambda_2`$ and $`z'+\Lambda_2`$ are covered, then $`\psi(z)=\psi(z')`$.

*Proof.* This is a finite check. An exhaustive branching over the tile that covers the next uncovered site gives exactly ten sets of tiles that meet
$`\Lambda_2`$ and cover it. Their restrictions to $`\Lambda_2`$ are the ten phases, which are different there. For the second part, the restrictions of the ten
phases to a $`5\times4`$ and to a $`4\times5`$ box are different. Both checks are in `verify.py` (claim 2). $`\square`$

For a packing $`P`$ of the torus let $`N=\bigcup_{u\in U}(u+\Lambda_2)`$. For $`z\notin N`$ the box $`z+\Lambda_2`$ is covered, so $`\psi(z)`$ is defined.

**Lemma 8 (refilling).** Let $`S`$ be a set of sites contained in a box of side at most $`L-10`$. Suppose that all sites of $`\partial S=\{z\notin S: z \text{ has a neighbour in }S\}`$ are
outside $`N`$ and have the same phase $`\psi`$. Then $`P'=(P\setminus S)\cup(\psi\cap S)`$ is a packing and $`U(P')=U(P)\setminus S`$. In particular $`|U(P)\cap S|=5(|P'|-|P|)`$ is a multiple of 5.

*Proof.* By the size of the box we may work in $`\mathbb Z^2`$ near $`S`$. *Packing.* Two centres from the same part have disjoint tiles. Let $`c\in P\setminus S`$ and
$`c'\in\psi\cap S`$ have $`\ell^1`$ distance at most 2. Take a lattice path of length at most 2 from $`c`$ to $`c'`$ and let $`z`$ be its last site outside $`S`$. Then $`z\in\partial S`$ and
$`|c-z|_1\le1`$. So $`c\in P\cap(z+\Lambda_2)=\psi\cap(z+\Lambda_2)`$. Then $`c,c'`$ are two centres of the perfect tiling $`\psi`$ at distance at most 2, so $`c=c'`$,
which contradicts $`c\notin S\ni c'`$. *Covered sites.* Let $`y\in S`$ and let $`c_0\in\psi`$ be the centre whose tile covers $`y`$. If $`c_0\in S`$, then $`c_0\in P'`$. If
$`c_0\notin S`$, then $`c_0\in\partial S`$, hence $`c_0\in P`$ by the definition of $`\psi(c_0)`$, and $`c_0\in P'`$. So all of $`S`$ is covered. Let $`y\notin S`$ be covered by $`c\in P`$. If $`c\notin S`$
then $`c\in P'`$. If $`c\in S`$ then $`y\in\partial S`$ and $`c\in y+\Lambda_2`$, so $`c\in\psi\cap S\subset P'`$. Let $`y\notin S`$ be vacant for $`P`$. Then $`y\in N`$, so $`y\notin\partial S`$. A
tile of $`P'`$ that covers $`y`$ would have its centre in $`\psi\cap S`$, and then $`y\in\partial S`$. So $`y`$ stays vacant. The last statement counts sites. $`\square`$

**Clusters.** Sites at $`\ell^\infty`$ distance 1 are called 8-adjacent. Let $`K`$ be an 8-connected component of $`N`$ and $`U_K=U\cap K`$. Then
$`K=\bigcup_{u\in U_K}(u+\Lambda_2)`$, and the sets $`U_K`$ are the components of $`U`$ for the relation $`|u-u'|_\infty\le5`$. This relation gives a graph of degree at most
$`11^2-1=120`$. Call $`K`$ **small** if it is contained in a box of side $`\lfloor L/2\rfloor`$ and **big** otherwise. A component with $`n`$ vacancies is contained in a box of side $`5n`$. So a big component has
more than $`\lfloor L/2\rfloor/5`$ vacancies, which is at least $`L/11`$ for $`L\ge110`$. A packing with $`V`$ vacancies has at most $`11V/L`$ big components.

For a small $`K`$ view the box in $`\mathbb Z^2`$. Let $`O(K)`$ be the component of the complement of $`K`$ (for neighbours) that contains the outside of the box, and let
$`\hat K`$ be the complement of $`O(K)`$. So $`\hat K`$ is $`K`$ with its holes filled. It lies in the same box.

**Lemma 9.** Let $`K`$ be small. (a) $`\partial\hat K`$ is disjoint from $`N`$. (b) All sites of $`\partial\hat K`$ have the same phase. So Lemma 8 applies to
$`S=\hat K`$. (c) Every other component of $`N`$ is either contained in $`\hat K`$ or disjoint from $`\hat K`$.

*Proof.* (c) and (a). If a site $`z\in O(K)`$ is 8-adjacent to a site $`h\in\hat K`$, then $`z`$ is 8-adjacent to $`K`$. Indeed if $`h\in K`$ this is clear. Otherwise $`h`$ lies in a hole. Then $`h,z`$
are not neighbours, so they are diagonal. The two common neighbours of $`h`$ and $`z`$ are both in $`K`$, because one that is not in $`K`$ would join
$`h`$ to $`O(K)`$. A site of $`N`$ that is 8-adjacent to $`K`$ belongs to $`K`$. So no site of $`O(K)\cap N`$ is 8-adjacent to $`\hat K`$. This gives (a), and it shows that an
8-connected component of $`N`$ other than $`K`$ cannot have sites both in $`O(K)`$ and in $`\hat K`$.

(b) By Lemma 7 it is enough that a set $`\partial^*\supset\partial\hat K`$ of sites outside $`N`$ is connected by neighbour steps. Let $`\partial^*`$ be the set of sites of $`O(K)`$ that are 8-adjacent to $`\hat K`$. By the
first part it is disjoint from $`N`$. Suppose $`\partial^*=A\sqcup B`$ with both parts nonempty and no site of $`A`$ a neighbour of a site of $`B`$. Each of $`A`$, $`B`$ contains a site of
$`\partial\hat K`$: if $`a\in A`$ is only diagonal to $`h\in\hat K`$, then a common neighbour $`u`$ of $`a`$ and $`h`$ is not in $`\hat K`$, so $`u\in O(K)`$ is a neighbour of $`h`$ and of $`a`$,
so $`u\in A\cap\partial\hat K`$. Let $`\Gamma`$ be the graph on the sites with all neighbour edges and with those diagonal edges whose two ends are both in
$`\hat K`$. Let $`f(e)=1`$ if $`e`$ is a neighbour edge that joins $`\hat K`$ to $`A`$, and $`f(e)=0`$ otherwise. I claim that $`\sum f`$ is even on every closed walk of $`\Gamma`$. The cycle space of
$`\Gamma`$ modulo 2 is generated by the unit squares and by the triangles made of a diagonal edge and two sides of its unit square. For a triangle with diagonal $`h,h'\in\hat K`$ and third vertex $`u`$,
the two sides $`hu`$ and $`h'u`$ have the same value of $`f`$. For a unit square, consider its vertices outside $`\hat K`$. If there are none or four of them, $`f=0`$. If there are exactly one, or two at
opposite corners, then each such vertex has both its edges going to $`\hat K`$, and $`f`$ is even. If there are two that are neighbours, both are in $`\partial^*`$, so both are in $`A`$ or both in
$`B`$, and $`f`$ sums to 2 or 0. If there are three, $`u,w,v`$ with $`w`$ in the middle, all three are in $`\partial^*`$ and $`u\sim w\sim v`$, so $`u,v`$ are in the same part and $`f`$ sums to 2 or 0. This proves the
claim. Now take $`a\in A`$, $`b\in B`$ with neighbours $`h_a,h_b\in\hat K`$. The set $`\hat K`$ is connected in $`\Gamma`$: $`K`$ is 8-connected, and each hole is connected and has a
neighbour in $`K`$. The set $`O(K)`$ is connected by neighbour steps. So there is a closed walk $`h_a\to h_b`$ in $`\hat K`$, then $`b`$, then $`b\to a`$ in $`O(K)`$, then $`h_a`$. Only its last step has
$`f=1`$. This is a contradiction. $`\square`$

**Lemma 10.** Let $`K`$ be small. Then $`|U_K|`$ is a multiple of 5. If another component of $`N`$ lies in $`\hat K`$, then $`|U_K|\ge8`$, hence $`|U_K|\ge10`$.

*Proof.* Refill first the components inside $`\hat K\setminus K`$, innermost first. Each refill removes exactly the vacancies in its filled set and leaves the other components of $`N`$ unchanged. At the end $`\hat K`$ contains only the
vacancies $`U_K`$, and Lemma 8 gives $`|U_K|\in5\mathbb Z`$. Let $`K_2\subset\hat K`$ be another component and $`u_2+\Lambda_2\subset K_2`$. No site of $`R=u_2+\Lambda_3`$ is in
$`K`$, because such a site would be in $`u_2+\Lambda_2`$ or 8-adjacent to it. So the $`7\times7`$ box $`R`$ lies in a hole of $`K`$. Each of the 7 columns of $`R`$, followed upwards from $`R`$, must meet $`K`$, otherwise the hole
would be joined to $`O(K)`$. A box $`u+\Lambda_2`$ meets at most 5 columns, so at least 2 of the boxes of $`K`$ meet these columns above $`R`$. The same holds below, on the left and on the right. A box that is used for two of the four sides would
meet the column range and the row range of $`R`$: for two perpendicular sides this is clear, and for above and below its row range is an interval that contains rows above and below $`R`$. Then it would meet $`R`$. So at least 8 different boxes occur. $`\square`$

**Lemma 11.** Let $`V_{min}=L^2-5p_{max}`$. Then $`V_{min}\le4L-4`$. Moreover $`V_{min}\le v_LL+C_6`$ with $`v_L=0`$ if $`5\mid L`$, $`v_L=1`$ if $`L\equiv1`$, and $`v_L=2`$ if
$`L\equiv2,3,4\pmod5`$. Let $`|P|=p_{max}-s`$. Then the small components of $`P`$ have together at most $`5s`$ vacancies, so there are at most $`s`$ of them.

*Proof.* The tiles with centres in $`\{1,\dots,L-2\}^2`$ in the best class of $`u+2v`$ mod 5 are disjoint, and there are at least $`(L-2)^2/5`$. So
$`V_{min}\le L^2-(L-2)^2`$.

Let $`L=5m+r`$ with $`r\in\{0,1,2\}`$. Take all centres with $`(u+2v\bmod L)\in\{2,7,\dots,5m-3\}`$. The tile at a centre of level $`n=u+2v\bmod L`$ covers one site of each of the levels $`n-2,\dots,n+2`$. Each level has $`L`$ sites, and a site
$`z`$ of level $`n+i`$, $`|i|\le2`$, is covered by exactly one tile of level $`n`$ (its centre is $`z`$ minus the unit vector or zero vector of level $`i`$). So the levels $`0,\dots,5m-1`$ are covered exactly once, and $`V=rL`$.

Let $`r\in\{3,4\}`$. On the strip $`\mathbb Z\times\mathbb Z_5`$ with coordinates $`(n,t)`$ take the centres with $`n\le1`$, $`n+2t\equiv0`$, the centre $`(2,4)`$, and the centres with $`n\ge4`$, $`n+2t\equiv r`$. These tiles are disjoint and leave exactly 5 sites uncovered. The same holds for the centres with
$`n\le1`$, $`t+2n\equiv0`$, the centre $`(2,1)`$, and the centres with $`n\ge4`$, $`t+2n\equiv2r`$. This is a finite check (`verify.py`, claim 4), since everything is a phase for $`n\le1`$ and for $`n\ge4`$. Use the phase $`u+2v\equiv0`$ in the open square $`0\le u,v\lt L`$. Across the line $`u=L`$ the same packing
reads $`(u-L)+2v\equiv0`$, so the phase changes from $`0`$ to $`r`$. Across $`v=L`$ it changes from $`0`$ to $`2r`$. Insert the first pattern along the line $`u=L-3+n`$ with $`t=v+3(L-3)`$ and the second along $`v=L-3+n`$ with $`t=u+2(L-3)`$. Leave out all tiles of both patterns with the coordinate along the wall at distance at most 8 from the crossing of the two walls. Outside a box of fixed
size around the crossing there is exactly one vacancy for each row and one for each column. Near the crossing use coordinates relative to the site $`(L-3,L-3)`$, say $`u=L-3+a`$ and $`v=L-3+b`$ modulo $`L`$. There the phase of the square reads
$`a+2b\equiv-3(L-3)`$, and the two wall patterns have $`t\equiv b+4(L-3)`$ and $`t\equiv a+3(L-3)`$ modulo 5. On the far sides of the walls $`L`$ is subtracted from a coordinate, which again changes these residues only by multiples of $`L`$. So the packing in the box around the crossing
depends only on $`L`$ mod 5, and its number of vacancies there is the same for all large $`L`$ in a residue class. Hence $`V\le2L+C_6`$ with one constant $`C_6`$. As a check, `verify.py` (claim 4) builds these packings for all $`L\equiv3,4`$ with $`23\le L\le74`$ and finds $`V-2L=103`$ for $`L\equiv3`$ and $`V-2L=108`$ for
$`L\equiv4`$ in every case.

For the next part refill small components one after the other until only big ones are left. The result has $`V_{p}-V_{small}`$ vacancies with
$`V_p=V_{min}+5s`$, and every packing has at least $`V_{min}`$. Each small component has at least 5 vacancies by Lemma 10. $`\square`$

**Lemma 12 (counting).** The number of sets $`U\subset\Lambda`$ with $`|U|=V`$ that have exactly $`k`$ components for the relation $`|u-u'|_\infty\le5`$ is at most
$`\binom{L^2}{k}\binom{V-1}{k-1}(120e)^V`$ for $`k\geq 1`$.

*Proof.* Choose the first site of each component and the sizes $`n_1+\dots+n_k=V`$. A connected set of $`n`$ vertices with a given root in a graph of degree at most $`\Delta`$ has a
spanning tree, which is a rooted subtree with $`n`$ vertices of the infinite $`\Delta`$-ary tree. There are $`\frac{1}{(\Delta-1)n+1}\binom{\Delta n}{n}\le(e\Delta)^n`$ of these. $`\square`$

## 5. Ratios of counts near close packing

Let $`q=p_{max}-s`$ with $`s\ge1`$, $`V=V_q=V_{min}+5s\le4L+5s`$, and also $`V\le v_LL+C_6+5s`$. Let $`J_q`$ be the number of packings of size $`q`$ in which every small component has at least 10 vacancies.

**Lemma 13.** $`A_q\le C_1L^2A_{q+1}+J_q`$, and $`J_q\le2^{24}\sum_{k\le k^*}\binom{L^2}{k}2^V(120e)^V`$ with $`k^*=\lfloor s/2\rfloor+\lfloor11V/L\rfloor`$. Here $`\binom{V-1}{k-1}`$ may replace $`2^V`$.

*Proof.* If $`P`$ is not counted in $`J_q`$, some small $`K`$ has $`|U_K|=5`$ by Lemma 10. By the same lemma $`\hat K`$ contains no other component. Refilling $`\hat K`$ gives a packing with $`q+1`$ tiles, by Lemma 8. Given this packing,
$`U_K`$ can be chosen in at most $`L^2(120e)^5`$ ways. Then $`occ(P)`$ is known, and Lemma 1 leaves $`2^{24}`$ choices. If $`P`$ is counted in $`J_q`$, then by Lemma 11 it has at most $`5s/10`$ small components, and it has at most
$`11V/L`$ big ones. Apply Lemmas 12 and 1. $`\square`$

Also $`A_{p_{max}-i}\ge\binom{p_{max}}{i}`$ by deleting tiles from one packing of size $`p_{max}`$, and $`p_{max}\ge L^2/6`$ for large $`L`$.

**Lemma 14.** There are absolute constants $`C_0,\varepsilon_1\gt 0`$ such that for $`L\ge C`$:
(a) If $`C_0L/\log L\le s\le\varepsilon_1L^2`$ then $`A_q\le2C_1L^2A_{q+1}`$.
(b) For $`1\le s\le\varepsilon_1L^2`$: $`A_q\le e^{(\lambda+\delta_L)L}A_{q+1}`$, and for $`2\le s\le\varepsilon_1L^2`$: $`A_q\le e^{(\lambda+\delta_L)L}A_{q+2}`$. Here $`\lambda=v_L\log(120e)`$, which is less than $`11.58`$ for $`v_L=2`$ and less than $`5.79`$ for $`v_L=1`$, and $`\delta_L\to0`$.
(c) If $`5\mid L`$ and $`1\le s\le C_0L/\log L`$, then $`A_q\le e^{\delta_LL}A_{q+1}`$.
(d) If $`s\le2C_0L/\log L`$ then $`\log A_q\le C_7L`$.

*Proof.* (a) Put $`\ell=\log(L^2/(6s))`$ and $`\theta=\log(240e)`$. For large $`L`$ (then $`s`$ is large) and $`s\leq \varepsilon_1L^2`$ we have $`k^*\le s/2+44+55s/L\le3s/5`$. Use $`\sum_{k\le m}\binom nk\le(en/m)^m`$ for $`1\le m\le n`$, which is increasing in $`m`$. So

```math
\log J_q\le17+\tfrac{3s}5(\ell+\log(10e))+\theta(4L+5s).
```

Further $`\log A_{q+1}\ge\log\binom{p_{max}}{s-1}\ge(s-1)\log\frac{p_{max}}{s-1}\ge(s-1)\ell`$. For $`s\ge10`$ the difference $`\log A_{q+1}-\log J_q`$ is at least

```math
\tfrac{3s}{10}\ell-\big(\tfrac35\log(10e)+5\theta\big)s-4\theta L-17 .
```

Choose $`\varepsilon_1`$ so small that $`\ell\ge10(\frac35\log(10e)+5\theta+2)`$ for all $`s\le\varepsilon_1L^2`$. Then the difference is at least $`\frac s5\ell-4\theta L-17`$. The function $`s\,\ell(s)`$ increases for $`s\lt L^2/(6e)`$. At
$`s=C_0L/\log L`$ we have $`\ell\ge\frac12\log L`$ for large $`L`$, so $`\frac s5\ell\ge C_0L/10`$. With $`C_0=50\theta`$ the difference is positive. So $`J_q\le A_{q+1}`$, and Lemma 13 gives (a).

(b) For $`s\ge C_0L/\log L`$ part (a) is stronger. For the second claim use it twice if $`s-1\ge C_0L/\log L`$. If $`s-1\lt C_0L/\log L\le s`$ use (a) and then the first claim. Let $`s\lt C_0L/\log L`$. In Lemma 13 use the factor $`\binom{V-1}{k-1}`$. We have $`V=O(L)`$ and
$`k\le k^*\le s/2+50=o(L)`$, so this factor is $`e^{o(L)}`$ uniformly. Also $`(120e)^V\le e^{\lambda L}(120e)^{C_6+5s}=e^{\lambda L+o(L)}`$. It remains to see that, for $`i=1,2`$ and $`s\geq i`$,

```math
\sum_{k\le k^*}\binom{L^2}k\le e^{o(L)}\binom{p_{max}}{s-i}.\tag{1}
```

If $`s\le400`$ the left side is at most $`L^{C}`$. If $`s\gt 400`$ then $`k^*\le\frac{3s}4`$, and the left side is at most $`(4eL^2/(3s))^{3s/4}\leq C^s(L^2/s)^{3s/4}`$, while the right side binomial is at least $`(L^2/(6s))^{s-2}\geq C^{-s}(L^2/s)^{s-2}`$. Since
$`3s/4\le s-2`$ the quotient is at most $`C^s=e^{o(L)}`$. So $`J_q\le e^{\lambda L+o(L)}A_{q+i}`$ for $`i=1,2`$. With Lemma 13 the case $`i=1`$ follows. For $`i=2`$ write
$`A_q/A_{q+2}\le C_1L^2A_{q+1}/A_{q+2}+J_q/A_{q+2}`$ and use the case $`i=1`$ at level $`q+1`$. Numerically $`\log(120e)=5.7874\ldots`$

(c) Now $`V_{min}=0`$, since a phase closes on the torus. So $`V=5s\lt L/11`$ for large $`L`$, and there are no big components. For $`s=1`$ we have $`V=5`$, so $`J_q=0`$. For $`s\ge2`$, Lemma 13 with $`k^*=\lfloor s/2\rfloor\le s-1`$ gives
$`J_q\le2^{24}(240e)^{5s}\sum_{k\le k^*}\binom{L^2}k`$. For $`1\le k\le i:=s-1`$ (and $`L`$ large) $`\binom{L^2}k\le L^{2k}/k!`$ and $`\binom{L^2/5}{i}\ge\binom{L^2/5}k\ge(L^2/10)^k/k!`$. So
$`J_q\le2^{24}(240e)^{5s}\,s\,10^s A_{q+1}`$, which is $`e^{o(L)}A_{q+1}`$. The term $`k=0`$ does not occur since $`V\gt 0`$.

(d) By Lemma 11 the number of components is at most $`s+11V/L\le s+50`$ and $`V\le5L`$ for large $`L`$. Lemmas 12 and 1 give $`A_q\le2^{24}(s+51)L^{2(s+50)}(240e)^{5L}`$. Here $`2(s+50)\log L\le4C_0L+100\log L`$. $`\square`$

**Proof of Theorem A (i), (ii), (iii) and of the part below the window.** Consider the triple $`p,p+1,p+2`$. If $`V_{p+2}\gt L^2/4`$, Lemma 6 with $`\varepsilon=1/4`$ bounds $`A_p/A_{p+2}`$ and $`A_{p+1}/A_{p+2}`$ by $`CL^4`$. Proposition 5 gives

```math
|G_{p+1}-G_p|\le CJL^{6}e^{-\mu(L/4-5)}.\tag{2}
```

Let $`V_{p+2}\le L^2/4`$. Each of the levels $`q=p,p+1`$ either has $`V_q\ge\varepsilon_1L^2`$, and Lemma 6 applies, or it has $`s\le\varepsilon_1L^2`$, and Lemma 14 applies.
- If $`p_{max}-(p+1)\ge C_0L/\log L`$, both ratios $`A_q/A_{q+1}`$ are at most $`CL^2`$, by Lemma 6 and Lemma 14(a). So (2) holds.
- If $`5\mid L`$, both ratios are at most $`e^{\delta_LL}`$ for a sequence $`\delta_L\to0`$, for all $`p`$. So $`|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+\delta_LL}`$.
- For all $`L`$ and $`p`$ the ratios $`A_q/A_{p+2}`$ are at most $`e^{(\lambda+\delta_L)L}`$, after enlarging $`\delta_L`$. (If exactly one of the two levels has $`s\le\varepsilon_1L^2`$, use the product of one polynomial bound and one bound from Lemma 14(b).) So $`|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+(\lambda+\delta_L)L/2}`$. If $`\mu\ge12`$, or if $`v_L=1`$ and $`\mu\ge6`$, then $`\frac\mu2-\frac\lambda2\ge\frac\mu2(1-\frac{5.79}6)\gt 0.017\mu`$.

There are at most $`L^2`$ levels. Summing the differences $`G_{p+1}-G_p`$ gives $`|G_p-G_0|\le Je^{-cL}`$ for all $`p`$ with $`p_{max}-p\ge C_0L/\log L`$ in all cases, and for all $`p\lt p_{max}`$ in the cases (i), (ii), (iii). $`\square`$

**Proof of Theorem B.** Let $`\kappa=\limsup\kappa_L`$. Then $`A_q/A_{p+2}\le e^{2(\kappa+o(1))L}`$ for $`q=p,p+1`$. For $`V_{p+2}\gt L^2/4`$ use (2). Otherwise Proposition 5 gives $`|G_{p+1}-G_p|\le CJL^4e^{-\mu(L/2-5)+(\kappa+o(1))L}`$, which is exponentially small for $`\mu\gt 2\kappa`$. Sum twice. $`\square`$

## 6. Crossing the exceptional levels

From now on $`5\nmid L`$ and $`\mu\lt 12`$. Let $`W`$ be the window of levels $`q\lt p_{max}`$ with $`p_{max}-q\le2C_0L/\log L`$.

**Lemma 15 (few exceptional levels).** For $`\eta\gt 0`$ let $`S_\eta=\{q\in W:A_q\gt e^{\eta L}A_{q+1}\}`$. For $`L\ge L_0`$, $`|S_\eta|\le C_7/\eta`$.

*Proof.* In the window $`A_{q+1}\le A_q`$. Indeed count pairs (packing of size $`q+1`$, one of its tiles): $`(q+1)A_{q+1}\le V_qA_q`$, since the centre of an added tile is vacant before. And $`V_q\le5L\le q+1`$. So all
terms of $`\sum_{q\in W}\log(A_q/A_{q+1})`$ are nonnegative. The sum is $`\log A_{q_0}-\log A_{p_{max}}\le C_7L`$ with $`q_0=\min W`$, by Lemma 14(d). $`\square`$

**Lemma 16 (the phase is determined).** Let $`5\nmid L`$ and $`20\le R\le L/4`$. Let $`P,P'`$ be packings with $`occ(P)=occ(P')\supset\Lambda_R`$. Then $`P`$ and $`P'`$ have the same phase on $`\Lambda_{R-2}`$.

*Proof.* All $`z\in\Lambda_{R-2}`$ have covered boxes $`z+\Lambda_2`$, so by Lemma 7 each of $`P,P'`$ has one phase on $`\Lambda_{R-2}`$, say $`\psi,\psi'`$. Let $`z=1_P-1_{P'}`$. By Lemma 1, for fixed $`n`$ the function $`m\mapsto z(m,n)`$ is a combination of at most 12 exponentials
$`x^m`$. So is $`f(m)=z(m+5,n)-z(m,n)`$, and it satisfies a linear recurrence of order at most 12 with nonzero last coefficient. For $`|n|\le R-2`$ and $`-18\le m\le13`$, $`f(m)=0`$ because $`\psi,\psi'`$ have period 5. So $`f=0`$. Since $`m\mapsto z(m,n)`$ has the periods 5 and $`L`$, it is
constant. Its sum over 5 consecutive sites in $`\Lambda_{R-2}`$ is $`1-1=0`$. So $`z=0`$ on these rows, and $`\psi=\psi'`$. $`\square`$

**Lemma 17 (a large covered box is not rare).** There is an absolute $`C_8`$ such that for every integer $`g\ge376`$, $`L\ge L_0(g)`$ and $`q'`$ with $`0\le p_{max}-q'\le2C_0L/\log L`$ the following holds. Let $`R=\lfloor L/(5g)\rfloor-4`$ and $`\psi_*=\{u+2v\equiv0\}`$. The number $`N_R(q')`$ of packings of size $`q'`$ that cover
$`\Lambda_R`$ and have phase $`\psi_*`$ on $`\Lambda_{R-2}`$ is at least $`L^{-C_8}e^{-C_8L/g^2}A_{q'}`$.

*Proof.* Put $`s'=p_{max}-q'`$. Cut the torus into $`g^2`$ boxes with sides $`\lfloor L/g\rfloor`$ or $`\lceil L/g\rceil`$. Let $`P`$ have size $`q'`$. It has at most $`5L`$ vacancies and at most $`s'`$ small components. Fewer than $`g^2/3`$ boxes contain more than $`15L/g^2`$ vacancies, and fewer than
$`g^2/3`$ boxes contain more than $`3s'/g^2`$ of the components $`U_K`$ with $`K`$ small. Choose a box $`b`$ of neither kind. Let $`x_b+\Lambda_h\subset b`$ with $`h=\lfloor(\lfloor L/g\rfloor-1)/2\rfloor`$. There are at least $`h/10-2\ge L/(25g)`$ disjoint annuli $`\{r_0-2\le|z-x_b|_\infty\le r_0+2\}`$ with $`h/2\le r_0-2`$ and $`r_0+2\le h`$. Since $`L/(25g)\gt 15L/g^2`$, one of
them has no vacancy. All sites with $`|z-x_b|_\infty=r_0`$ are then outside $`N`$, and they form a circuit of neighbours, so they have one phase. Lemma 8 applies to $`S=x_b+\Lambda_{r_0-1}`$. Refilling gives $`P'`$ with $`m/5`$ more tiles, $`m=|U(P)\cap S|\le15L/g^2`$. It covers $`x_b+\Lambda_{r_0}`$.

Next delete $`m/5`$ tiles far away. If $`m\gt 0`$ let $`a=\lceil\sqrt m\rceil+2`$, so $`a^2\le2m+C\le L/100`$ for large $`L`$. A grid of disjoint $`a\times a`$ squares has more than $`5L`$ squares that do not meet $`b+\Lambda_3`$. So one of them, $`\Sigma`$, has no vacancy of $`P`$. The packings $`P`$ and $`P'`$ have the same centres outside $`S`$, in particular in $`\Sigma`$. The inner square of side $`a-2`$ is covered by tiles with centres in $`\Sigma`$, so $`\Sigma`$ contains at least $`(a-2)^2/5\ge m/5`$ centres. Delete the first $`m/5`$ of them. The result $`P''`$ has $`q'`$ tiles and covers
$`x_b+\Lambda_{r_0}`$, with $`r_0\ge h/2\ge L/(5g)`$.

*Number of preimages.* Record $`b,r_0,m`$, the position of $`\Sigma`$, the set of deleted centres in $`\Sigma`$, and $`U(P)\cap S`$. The first four take at most $`L^{C}`$ values, and the fifth at most $`2^{a^2}\le e^{C+CL/g^2}`$. Because the annulus has no vacancy, vacancies inside and outside of it have distance at least 6, so $`U(P)\cap S`$ is a union of components $`U_K`$ contained in $`b`$.
These $`K`$ are small, since they lie in $`b+\Lambda_2`$. By Lemma 12 the number of choices for $`U(P)\cap S`$ is at most $`CL^2\cdot L^{2\cdot3s'/g^2}(240e)^{15L/g^2}`$, and $`6(s'/g^2)\log L\le12C_0L/g^2`$. These data give $`P'`$ and $`occ(P)=occ(P')\setminus(U(P)\cap S)`$. Lemma 1 leaves $`2^{24}`$ choices for $`P`$.

So at least $`L^{-C}e^{-CL/g^2}A_{q'}`$ packings of size $`q'`$ cover some box $`x+\Lambda_{r}`$ with $`r=\lceil L/(5g)\rceil`$. By translation and the choice of $`x`$, at least an $`L^{-2}`$ part as many cover $`\Lambda_r`$. Let such a packing have phase $`\psi`$ on $`\Lambda_{r-2}`$. If $`\psi`$ is of the form $`u-2v\equiv c`$, apply the
reflection $`v\mapsto-v`$. Then a translation by $`(a,0)`$ with $`|a|\le2`$ changes the phase to $`\psi_*`$. The result covers $`\Lambda_{r-2}\supset\Lambda_R`$. At most 10 maps are used, and each is injective. $`\square`$

**Lemma 18 (local formula for the gap).** Let $`5\nmid L`$, $`q,q+1\le p_{max}`$, $`q\in W`$, and $`R`$ as in Lemma 17. There is a number $`\nu`$ that depends on $`H`$, $`L`$ and $`R`$, but not on $`q`$, with

```math
|G_q-\nu|\le 13\cdot2^{12}\,(1+\sqrt5)\,Je^{-\mu(R/2-4)}\Big(\frac{\max(A_q,A_{q+1})}{N_R(q+1)}\Big)^{1/2}.
```

*Proof.* Put $`D=D_0`$, the $`\ell^1`$ ball of radius 2, $`\omega=D`$ in Lemma 2, $`\phi_1=\langle1_D|`$ and $`\phi_0=\sum_{j\in T_0}\langle1_{D\setminus T_j}|`$. For $`\zeta\subset\Lambda\setminus\Lambda_R`$ let $`w(\zeta)`$ be the number of packings of size $`q+1`$ with covered set $`\Lambda_R\cup\zeta`$ and phase $`\psi_*`$ on $`\Lambda_{R-2}`$. By Lemma 16, if $`w(\zeta)\gt 0`$ then
all packings with this covered set have phase $`\psi_*`$. Also $`\|w\|^2\ge\sum w=N_R(q+1)`$. Let $`\chi=w/\|w\|`$ and

```math
\beta_1=\langle1_{\Lambda_R}|\otimes\langle\chi|,\qquad\beta_0=\phi_0\otimes\langle1_{\Lambda_R\setminus D}|\otimes\langle\chi| .
```

Then $`\beta_1\Psi_{q+1}=\|w\|`$, and $`\beta_0\Psi_q=\|w\|`$ by Lemma 2. So

```math
\|w\|G_q=\sum_X(\beta_1h_X\Psi_{q+1}-\beta_0h_X\Psi_q).
```

Terms with $`X\cap D=\emptyset`$ vanish by Lemma 2, as in Lemma 3. Terms with $`X\cap D\ne\emptyset`$ and $`X\not\subset\Lambda_{\lfloor R/2\rfloor}`$ have diameter at least $`R/2-2`$. Together they are at most $`13Je^{-\mu(R/2-2)}(\|\Psi_{q+1}\|+\sqrt5\|\Psi_q\|)`$. This gives the error term, with Lemma 1.

Let $`X\cap D\neq\emptyset`$, $`X\subset\Lambda_{\lfloor R/2\rfloor}`$, and $`Y=X\cup D`$. Read $`h_X`$ as an operator on $`Y`$. *Level $`q+1`$.* The vector $`(\langle1_{\Lambda_R\setminus Y}|\otimes\langle\zeta|)\Psi_{q+1}`$ on $`Y`$ has an entry at $`\xi\subset Y`$ only if $`|\Lambda_R\setminus Y|+|\xi|+|\zeta|=5(q+1)`$. If $`w(\zeta)\gt 0`$ then
$`|\Lambda_R|+|\zeta|=5(q+1)`$, so $`\xi=Y`$. The entry at $`\xi=Y`$ is $`w(\zeta)`$. So $`\beta_1h_X\Psi_{q+1}=\|w\|\langle1_Y|h_X|1_Y\rangle`$.
*Level $`q`$.* Now only $`\xi`$ with $`|\xi|=|Y|-5`$ occur. Let $`w(\zeta)\gt 0`$. I claim that the number of packings $`P`$ of size $`q`$ with covered set $`(\Lambda_R\setminus Y)\cup\xi\cup\zeta`$ is $`w(\zeta)\,g_Y(\xi)`$, where $`g_Y(\xi)`$ depends only on $`Y,\xi,R`$.
Let $`r_1=\lfloor3R/4\rfloor`$ and $`S=\Lambda_{r_1}`$. The sites with $`|z|_\infty=r_1+1`$ have covered boxes $`z+\Lambda_2`$ for $`P`$, and they form a circuit of neighbours. So they have one phase $`\psi`$, and Lemma 8 gives $`P'=(P\setminus S)\cup(\psi\cap S)`$ with covered set
$`\Lambda_R\cup\zeta`$. By Lemma 16 and $`w(\zeta)\gt 0`$, $`\psi=\psi_*`$. So $`P\mapsto(P',P\cap S)`$ is an injective map. Its first component is one of the $`w(\zeta)`$ packings counted by $`w`$. Its second component $`\sigma\subset S`$ has the property
that $`(\psi_*\setminus S)\cup\sigma`$ is a packing of $`\mathbb Z^2`$ with covered set $`\mathbb Z^2\setminus(Y\setminus\xi)`$. This is because $`P`$ and $`\psi_*`$ agree at all centres in the boxes $`z+\Lambda_2`$, $`|z|_\infty=r_1+1`$, and only these centres outside $`S`$ have tiles that can meet or
touch the tiles with centres in $`S`$. Conversely, let $`P'`$ be counted by $`w(\zeta)`$ and let $`\sigma`$ have this property. For the same reason $`(P'\setminus S)\cup\sigma`$ is a packing with covered set $`(\Lambda_R\setminus Y)\cup\xi\cup\zeta`$. Its size is $`q`$ by counting sites. Let $`g_Y(\xi)`$ be the number of such
$`\sigma`$. This proves the claim. So

```math
\beta_0h_X\Psi_q=\|w\|\sum_{\xi}g_Y(\xi)\,(\phi_0\otimes\langle1_{Y\setminus D}|)h_X|\xi\rangle .
```

Hence the sum of these terms is $`\|w\|\nu`$ with

```math
\nu=\sum_{X\cap D\ne\emptyset,\ X\subset\Lambda_{\lfloor R/2\rfloor}}\Big(\langle1_Y|h_X|1_Y\rangle-\sum_\xi g_Y(\xi)(\phi_0\otimes\langle1_{Y\setminus D}|)h_X|\xi\rangle\Big),
```

which does not contain $`q`$. $`\square`$

**End of the proof of Theorem A.** Let $`5\nmid L`$ and $`\mu\lt 12`$. (For $`\mu\ge12`$ take $`S=\emptyset`$.) Choose an integer $`g\ge376`$ with $`g\ge C_9/\mu`$ and $`g\leq C(1+1/\mu)`$, and $`\eta=\mu/(40g)`$. Let $`S=S_\eta`$. By Lemma 14(a), for large $`L`$ no level with $`p_{max}-q\ge C_0L/\log L`$ is in $`S_\eta`$. So $`S`$ lies in the stated range, and $`|S|\le C_7/\eta\le C(1+\mu^{-2})`$ (for $`\mu\ge1`$ the factor $`g/\mu`$ is bounded, for $`\mu\lt 1`$ it is at most $`C\mu^{-2}`$).
For $`q\in W\setminus S`$ Lemmas 17 and 18 give, with $`R/2\ge L/(10g)-3`$,

```math
|G_q-\nu|\le CJL^{C}\exp\Big[-\frac{\mu L}{10g}+\frac{\eta L}2+\frac{C_8L}{2g^2}\Big].
```

With $`C_9=20C_8`$ the last term is at most $`\mu L/(40g)`$, and $`\eta L/2=\mu L/(80g)`$. So $`|G_q-\nu|\le Je^{-cL}`$ with $`c=\mu/(20g)`$, for large $`L`$.
The window contains a level $`q_1`$ with $`C_0L/\log L\le p_{max}-q_1\le2C_0L/\log L`$. It is not in $`S`$. At this level $`|G_{q_1}-G_0|\le Je^{-c'L}`$ by section 5. So $`|\nu-G_0|\le Je^{-cL}+Je^{-c'L}`$. This gives the claim for all $`q\in W\setminus S`$. Levels below the window were treated in section 5. $`\square`$

The consequences follow by summing the gaps: $`E_p-E_0-p(E_1-E_0)=\sum_{j\lt p}(G_j-G_0)`$, with at most $`L^2`$ terms.

## 7. What is known numerically about the open levels (no proof, not used above)

`verify.py` prints the exact maximum of $`\frac1L\log(A_q/A_{q+1})`$ for small tori. The complete statement for all $`\mu`$ needs that this quantity tends to zero for $`L\equiv1,2,3,4\pmod5`$ too. I have no proof of this and no counterexample.
