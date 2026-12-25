# Gauging a cyclic group and the two transparent Haagerup-Izumi classes

## 0. Setting and result

$`N\ge 3`$ is odd, $`G=\mathbb Z_N`$, $`d^2=Nd+1`$, $`a=1/d`$, $`\theta=-1/(d-1)=-a/(1-a)`$, $`\kappa=\theta(\theta-1)=d/(d-1)^2`$.
Both roots $`d=d_\pm`$ are allowed. $`d`$ is irrational, because $`N^2+4`$ is not a square for $`N\ge 1`$. Also $`a^2+Na=1`$.

An **HI matrix** is a complex $`N\times N`$ matrix, indexed by $`G`$, with

- (E1) $`A(g,h)=A(-h,g-h)=A(h-g,-g)`$,
- (C) $`\sum_m A(m,g+h)A(g,m+k)A(h,m+l)=A(g+l,k)A(h+k,l)-a\,\delta_g\delta_h`$.

By [GSY, Theorem 2.3] such a matrix also satisfies

- (E2) $`\sum_r A(r,0)=-a`$,
- (E3) $`\sum_r A(h+r,k)A(k,r)=\delta_h-a\,\delta_k`$.

$`\mathcal C(A)`$ is the fusion category that [GSY, Theorem 2.5] reconstructs from $`A`$ (see also [EG, Theorem 2(a)]).
For $`e\in G`$ with $`e^2=1`$ let

```math
J_e=\{\text{HI matrices } A:\ A(g,h)=A(eh,eg)\text{ for all }g,h\}.
```

An $`e`$ with $`e^2=1`$ is a choice of a sign at every prime dividing $`N`$. If $`N`$ has $`\omega`$ distinct prime divisors, there are $`2^\omega`$ of them.
The **Izumi class** (Q-system type) consists of the HI matrices with $`A(g,0)=\delta_g+\theta`$ for all $`g`$ [GSY, Definition 2.7].

**Theorem.** Let $`N\ge 3`$ be odd with $`\omega`$ distinct prime divisors.

1. Transparent solutions correspond to HI matrices, the $`S_4`$ solutions are exactly $`J_1`$, and strict $`A_4`$ means "not in $`J_1`$".
2. The Izumi class equals $`J_{-1}`$. Gauging $`G`$ is a bijection between the $`S_4`$ class $`J_1`$ and the Izumi class $`J_{-1}`$.
3. The $`2^\omega`$ classes $`J_e`$ are pairwise disjoint and have the same finite nonzero size. Gauging $`G`$ maps $`J_e`$ onto $`J_{-e}`$.
4. If $`N`$ is not a prime power, there are strict-$`A_4`$ categories whose $`G`$-gauging is strict $`A_4`$ again, for both values of $`d`$.
   Moreover $`|\text{strict }A_4|\ge(2^\omega-1)\,|S_4|`$, for solutions and for categories up to equivalence. So the two finite classes have
   different sizes, and no bijection of any kind exists.
5. If one unitary Izumi category exists for $`N`$, statement 4 also holds inside the unitary categories. This applies to $`N=15,21,33,35,39`$ by [GSY, Table 1].

So the answer to the question is **no**. The smallest group covered is $`\mathbb Z_{15}`$. In general the correspondence holds at $`N`$ if and only if every
strict-$`A_4`$ solution is of Izumi type, and it holds if and only if the two classes have equally many solutions.
For $`N=3,5,7,9`$ the counts of Huang and Lin are equal, so it holds there. Prime powers $`N\ge 11`$ remain open.

Sources: [HL] arXiv 2007.00670, [GSY] arXiv 2609.25185, [EG] arXiv 1506.03546, [H] arXiv 2609.15986.

## 1. Dictionary

Write $`k`$ for the object $`\alpha^k\rho`$. The fusion rules read $`\alpha^i\cdot k=i+k`$, $`k\cdot\alpha^i=k-i`$, and
$`k\otimes l=\alpha^{k-l}\oplus\bigoplus_m m`$. The symbol $`F^{l_1l_2l_3}_{l_4}(l_5,l_6)`$ has the channel $`l_5`$ in $`l_1\otimes l_2`$ and $`l_6`$ in $`l_2\otimes l_3`$.
The transparent constraints [HL, Definition 4.1] say the following. Symbols with an invertible external label are 1. With four noninvertible external labels, the value is $`a`$ if both
$`l_5,l_6`$ are invertible and $`a^{1/2}`$ if exactly one is. The all-noninvertible symbols are invariant under four shifts by $`\eta\in G`$.

**Lemma 1.1.** In a transparent solution the all-noninvertible symbols are

```math
F^{l_1l_2l_3}_{l_4}(l_5,l_6)=A(l_2+l_4-l_1-l_3,\ l_5+l_6-l_1-l_3),\qquad A(p,q)=F^{\rho\rho\rho}_{p}(\rho,q).
```

*Proof.* The four shifts add $`\eta`$ to the labels in positions $`\{1,2,6\}`$, $`\{2,3,5\}`$, $`\{3,4,6\}`$, $`\{1,4,5\}`$. All four preserve $`p=l_2+l_4-l_1-l_3`$ and $`q=l_5+l_6-l_1-l_3`$.
Shifts by $`\eta_1,\dots,\eta_4`$ make $`l_1=l_2=l_3=l_5=0`$ if $`\eta_1+\eta_4=-l_1`$, $`\eta_1+\eta_2=-l_2`$, $`\eta_2+\eta_3=-l_3`$, $`\eta_2+\eta_4=-l_5`$.
The determinant of this system is $`2`$, which is a unit modulo $`N`$. After the shift $`l_4=p`$ and $`l_6=q`$. $`\square`$

**Lemma 1.2.** Tetrahedral rotations act on $`A`$ by the maps in (E1). Tetrahedral reflections act by these maps composed with $`A(p,q)\mapsto A(q,p)`$.

*Proof.* The tetrahedron of $`F^{l_1l_2l_3}_{l_4}(l_5,l_6)`$ has the four triples $`\{1,2,5\},\{5,3,4\},\{2,3,6\},\{1,6,4\}`$ (the four fusion vertices). All labels are self-dual.
The tetrahedral group consists of the 24 permutations of the six positions that preserve this set of triples.
The rotation $`1\to2\to5\to1`$, $`3\to4\to6\to3`$ replaces $`(l_1,\dots,l_6)`$ by $`(l_2,l_5,l_4,l_6,l_1,l_3)`$. Then
$`p'=l_5+l_6-l_2-l_4=q-p`$ and $`q'=l_1+l_3-l_2-l_4=-p`$, which is (E1).
The double transpositions $`1\leftrightarrow3,\ 5\leftrightarrow6`$ and $`1\leftrightarrow3,\ 2\leftrightarrow4`$ preserve $`p`$ and $`q`$. These elements generate the rotation group $`A_4`$.
The reflection $`2\leftrightarrow5`$, $`4\leftrightarrow6`$ (positions 1 and 3 fixed) exchanges $`p`$ and $`q`$. It generates $`S_4`$ together with $`A_4`$. $`\square`$

(The program enumerates all 24 permutations and confirms the action exactly.)

So an $`A_4`$-invariant solution satisfies (E1), and it is $`S_4`$-invariant if and only if $`A`$ is symmetric, that is $`A\in J_1`$. Huang and Lin show that $`A_4`$ invariance
is automatic in the transparent gauge [HL, Section 4, before Table 1].

**Proposition 1.3.** The transparent solutions are exactly the symbols of Lemma 1.1 with $`A`$ an HI matrix. The solution with matrix $`A`$ describes a category equivalent to $`\mathcal C(A)`$.

*Proof.* (Solutions give HI matrices.) (E1) is Lemma 1.2. The pentagon [HL, (2.2)] is

```math
F^{fcd}_e(g,l)\,F^{abl}_e(f,k)=\sum_h F^{abc}_g(f,h)\,F^{ahd}_e(g,k)\,F^{bcd}_k(h,l).
```

Take the nine labels $`a,b,c,d,e,f,g,k,l`$ noninvertible and put
$`g'=b+g-a-c`$, $`h'=c+k-b-d`$, $`k'=f+d-c-e`$, $`l'=a+l-b-e`$ and $`m=h+e-a-d`$.
Lemma 1.1 gives for the three factors on the right with $`h`$ noninvertible $`A(g',m+k')`$, $`A(m,g'+h')`$, $`A(h',m+l')`$. It gives for the left factors
$`A(c+e-f-d,\,g+l-f-d)`$ and $`A(b+e-a-l,\,f+k-a-l)`$. By (E1) in the form $`A(p,q)=A(q-p,-p)`$ these are $`A(g'+l',k')`$ and $`A(h'+k',l')`$.
An invertible $`h`$ occurs in the sum if and only if $`h=\alpha^{b-c}`$, $`g=a-b+c`$ and $`k=b-c+d`$, that is $`g'=h'=0`$. Its contribution is $`a^{1/2}\cdot1\cdot a^{1/2}=a`$.
So the pentagon is (C) at $`(g',h',k',l')`$. With $`a=c=d=e=0`$ we get $`g'=b+g`$, $`h'=k-b`$, $`k'=f`$, $`l'=l-b`$, so every index in (C) occurs.

(HI matrices give solutions.) Let $`B`$ be an HI matrix. By [GSY, (E.17)-(E.19)] the category $`\mathcal C(B)`$ is generated by endomorphisms $`\alpha_z,\rho`$ of a Leavitt algebra with
$`\alpha_z(s)=s`$, $`\alpha_z(t_g)=t_{g+2z}`$, $`\rho(s)=as+b\sum_g t_gt_g`$ with $`b^2=a`$, and

```math
\rho(t_g)=b\,s\,t'_{-g}+t_{-g}ss'+\sum_{h,k}B(h+g,k+g)\,t_ht_{h+k+g}t'_k .
```

Here $`s\in\mathrm{Hom}(1,\rho^2)`$, $`t_k\in\mathrm{Hom}(\alpha_k\rho,\rho^2)`$, the tensor product is composition, $`s's=1`$, $`t'_kt_m=\delta_{km}`$ and $`s't_m=t'_ms=0`$.
Applying $`\alpha_x`$ shows that $`t_{z+x-y}`$ spans $`\mathrm{Hom}(\alpha_z\rho,\alpha_x\rho\,\alpha_y\rho)`$ and that $`s`$ spans $`\mathrm{Hom}(\alpha_{x-y},\alpha_x\rho\,\alpha_y\rho)`$.
Take these vectors, and $`1`$ whenever one of the two factors is invertible, as the basis of the splitting spaces.

*Four noninvertible external labels $`x,y,z,w`$.* The left tree with channel $`e`$ is $`t_{e+x-y}t_{w+e-z}`$, or $`s`$ for the invertible channel (then $`w=x-y+z`$).
The right tree with channel $`f`$ is $`\alpha_x\rho(t_{f+y-z})\,t_{w+x-f}`$, or $`\alpha_x\rho(s)`$ for the invertible channel (then again $`w=x-y+z`$).
In $`\alpha_x\rho(t_g)t_{w+x-f}`$ with $`g=f+y-z`$ the last term of $`\rho(t_g)`$ survives for $`k=w-x-f`$. With $`h=e-x-y`$ it gives

```math
\sum_e B(e+f-x-z,\ y+w-x-z)\,t_{e+x-y}\,t_{w+e-z}.
```

The term $`b\,s\,t'_{-g}`$ survives if and only if $`w=x-y+z`$ and gives $`b`$ times the invertible left tree. The term $`t_{-g}ss'`$ gives $`0`$.
For the invertible right channel, $`\alpha_x\rho(s)=as+b\sum_e t_{e+x-y}t_{e+x-y}`$, and $`w+e-z=e+x-y`$.
So (right tree $`f`$) $`=\sum_e M_{ef}`$ (left tree $`e`$), with $`M_{ef}=B(e+f-x-z,\,p)`$, $`p=y+w-x-z`$, bordered by $`b`$ and $`a`$ when $`p=0`$.

*Inverse.* The matrix with entries $`B(p,\,e+f-x-z)`$, bordered in the same way when $`p=0`$, is inverse to $`M`$.
For $`p\ne0`$ this is (E3). For $`p=0`$ the block of noninvertible channels is $`a+(\delta-a)=\delta`$ by (E3), the mixed entries are $`ab+b\sum_rB(r,0)=0`$ by (E2) and $`B(0,r)=B(r,0)`$ (which is (E1)),
and the corner is $`a^2+Nb^2=1`$. So the coefficients of left trees in terms of right trees are the symbols of Lemma 1.1 with $`A=B`$.

*Some invertible external label.* Both trees are then the same word, so the symbol is 1.
If exactly one external label is invertible, the common word is: $`t_{w+x+y-z}`$ (first label $`\alpha_x`$), $`t_{w+x-y-z}`$ (second label $`\alpha_y`$), $`t_{w+z+x-y}`$ (third label $`\alpha_z`$).
If only the fourth label is invertible, the left tree with channel $`e`$ is $`t_{e+x-y}s`$. The right tree is $`\alpha_x\rho(t_{f+y-z})s=t_{2x-f-y+z}\,s`$.
Here $`w=e-z=x-f`$, so $`2x-f-y+z=e+x-y`$, and the words agree.
If exactly two are noninvertible, both trees are $`s`$ or both are $`1`$, since $`\alpha_x(s)=s`$ and $`\rho(1)=1`$. If none is, both are 1. (By the fusion rules the number of noninvertible external labels is never one.)

The coefficients of an actual category satisfy the pentagon, so this is a transparent solution with matrix $`B`$, and the category it describes is $`\mathcal C(B)`$. $`\square`$

*Remark 1.4 (conventions).* With fusion trees (the dual bases) in place of splitting trees the coefficients of left trees are $`M_{ef}`$, that is $`A=B^T`$. Nothing below depends on this choice.
$`B^T`$ is an HI matrix by the first half of the proof (it satisfies (E1), and dual trees obey the same pentagon). Transposition preserves every $`J_e`$.
For the transform of Section 2, $`P_H(B^T)`$ is the transpose of $`P_HB`$ relabelled by $`(P,u)\mapsto(P,u^{-1})`$, and relabelling also preserves every $`J_e`$.

**Fact 1.5** [EG, Theorem 2(b)]. $`\mathcal C(A)\simeq\mathcal C(A')`$ as tensor categories if and only if $`A'(g,h)=A(ug,uh)`$ for a unit $`u`$ modulo $`N`$.

Units commute with $`e`$, so relabelling preserves each $`J_e`$. Hence "$`S_4`$" and "strict $`A_4`$" are properties of the category, not only of the chosen solution.

## 2. Hall transforms

Let $`G=K\oplus H`$ with $`|K|,|H|`$ coprime (either may be trivial). For an HI matrix $`A`$ put

```math
(P_HA)\big((P,u),(Q,v)\big)=\frac1{|H|}\sum_{x,y\in H}A(P+x,Q+y)\,\overline{u(y/2)}\,v(x/2),\qquad P,Q\in K,\ u,v\in\widehat H .
```

**Lemma 2.0** (also [GSY, Theorem E.12]). If $`A`$ satisfies (E1), (E2), (E3) and (C), then so does $`B=P_HA`$, for the cyclic group $`K\times\widehat H`$ of order $`N`$ and the same $`d`$.

*Proof.* The proof is direct and does not use other results. All small letters $`x,y,r,s,t,z`$ run over $`H`$. Orthogonality is used in the form $`\sum_{\eta\in\widehat H}\eta(z/2)=|H|\delta_z`$.

(E1). In the sum for $`B((-Q,v^{-1}),(P-Q,uv^{-1}))`$ call the summation variables $`x',y'`$ and put $`x'=-y`$, $`y'=x-y`$. The matrix entry is $`A(-(Q+y),(P+x)-(Q+y))=A(P+x,Q+y)`$ by (E1) for $`A`$.
The character factor is $`v(y'/2)\,(uv^{-1})(x'/2)=v((x-y)/2)\,u(-y/2)\,v(y/2)=\overline{u(y/2)}\,v(x/2)`$. So the value is $`B((P,u),(Q,v))`$. The second equality in (E1) is the first one applied twice.

(E2). $`\sum_{P,u}B((P,u),(0,1))=\frac1{|H|}\sum_P\sum_{x,y}A(P+x,y)\sum_u\overline{u(y/2)}=\sum_{P,x}A(P+x,0)=-a`$.

(E3). In $`\sum_{R,w}B((P+R,uw),(Q,v))\,B((Q,v),(R,w))`$ expand the factors with variables $`(x,y)`$ and $`(x',y')`$. The sum over $`w`$ of $`\overline{w(y/2)}\,w(x'/2)`$ gives $`|H|\delta_{x',y}`$. Put $`x=y'+z`$. The sum becomes

```math
\frac1{|H|}\sum_{z,y}\overline{u(y/2)}\,v(z/2)\sum_{R,y'}A(P+z+R+y',\,Q+y)\,A(Q+y,\,R+y').
```

By (E3) for $`A`$ the inner sum is $`\delta_P\delta_z-a\,\delta_Q\delta_y`$. The result is $`\delta_P\delta_{u,1}-a\,\delta_Q\delta_{v,1}`$.

(C). Take the indices $`g=(P,\chi)`$, $`h=(Q,\psi)`$, $`k=(R,\lambda)`$, $`l=(S,\mu)`$ and the summation index $`m=(M,\eta)`$. Expand the three factors on the left with variables $`(t,z)`$, $`(x,r_0)`$, $`(y,s_0)`$.
The factors that contain $`\eta`$ are $`\overline{\eta(z/2)}\,\eta(x/2)\,\eta(y/2)`$, so the sum over $`\eta`$ gives $`|H|\delta_{z,x+y}`$. Put $`r_0=t+r`$ and $`s_0=t+s`$. The remaining characters are

```math
(\chi\psi)(t/2)\,\overline{\chi((t+r)/2)}\,\overline{\psi((t+s)/2)}\,\lambda(x/2)\,\mu(y/2)=\overline{\chi(r/2)}\,\overline{\psi(s/2)}\,\lambda(x/2)\,\mu(y/2)=:W .
```

With $`n=M+t`$, which runs over $`G`$, the left side of (C) for $`B`$ is

```math
\frac1{|H|^2}\sum_{x,y,r,s}W\sum_{n\in G}A(n,P+x+Q+y)\,A(P+x,n+R+r)\,A(Q+y,n+S+s).
```

The first term on the right side of (C) for $`B`$ is $`B((P+S,\chi\mu),(R,\lambda))\,B((Q+R,\psi\lambda),(S,\mu))`$. Expand it with the variables $`(x+s,r)`$ and $`(y+r,s)`$. The character factor is
$`\overline{(\chi\mu)(r/2)}\,\lambda((x+s)/2)\,\overline{(\psi\lambda)(s/2)}\,\mu((y+r)/2)=W`$, so this term is

```math
\frac1{|H|^2}\sum_{x,y,r,s}W\,A(P+x+S+s,R+r)\,A(Q+y+R+r,S+s).
```

Finally $`\frac1{|H|^2}\sum_{x,y,r,s}W\,a\,\delta_{P+x}\delta_{Q+y}=a\,\delta_P\delta_Q\,\delta_{\chi,1}\delta_{\psi,1}`$. So (C) for $`B`$ is the average with weight $`W`$ of (C) for $`A`$ at $`(P+x,Q+y,R+r,S+s)`$. $`\square`$

**Fact 2.1** [GSY, Theorem 4.2 and Corollary E.16]. $`\mathcal C(P_HA)`$ is the
category of bimodules in $`\mathcal C(A)`$ over $`\bigoplus_{h\in H}\alpha^h`$. For $`H=G`$ this is the gauging of $`G`$. Write $`P_G`$ for it.
The answer to the question uses only the case $`H=G`$ of this fact, which the problem statement itself takes as known. For a proper $`H`$ the proofs below use $`P_H`$ only as a map on matrices (Lemma 2.0). The bimodule interpretation for a proper $`H`$ explains where the counterexamples come from, but no proof step needs it.

Character orthogonality gives $`P_{\widehat H}P_H=\mathrm{id}`$ with $`\widehat{\widehat H}=H`$, so $`P_H`$ is a bijection on HI matrices.

An integer $`e`$ with $`e^2=1`$ modulo $`N`$ acts on every cyclic group of order $`N`$, so $`J_e`$ makes sense for $`K\times\widehat H`$. Let $`\eta_H`$ be the sign vector that is $`-1`$ on $`H`$ and $`+1`$ on $`K`$.

For a cyclic group $`L`$ of order $`N`$ the set $`J_e`$ is defined by the same formula with indices in $`L`$. Any isomorphism $`\phi:L\to\mathbb Z_N`$ commutes with multiplication by $`e`$, so it carries $`J_e`$ for $`L`$ onto $`J_e`$ for $`\mathbb Z_N`$.
Two isomorphisms differ by a unit modulo $`N`$, and relabelling by a unit preserves $`J_e`$. So in the next lemma $`K\times\widehat H`$ may be identified with $`\mathbb Z_N`$ by any isomorphism, and the statement does not depend on the choice.

**Lemma 2.2.** $`P_H`$ maps $`J_e`$ bijectively onto $`J_{e\eta_H}`$. In particular $`P_G`$ maps $`J_e`$ onto $`J_{-e}`$.

*Proof.* Let $`A\in J_e`$ and $`B=P_HA`$. In the sum replace $`A(P+x,Q+y)`$ by $`A(eQ+ey,eP+ex)`$ and put $`x'=ey`$, $`y'=ex`$. The character factor is $`\overline{u(ex'/2)}\,v(ey'/2)`$. Hence
$`B((P,u),(Q,v))=B((eQ,v^{-e}),(eP,u^{-e}))`$, which is the symmetry for the sign vector $`e`$ on $`K`$ and $`-e`$ on $`\widehat H`$. The inverse map is of the same form, so it maps $`J_{e\eta_H}`$ into $`J_e`$. $`\square`$

## 3. The Izumi class is $`J_{-1}`$

**Lemma 3.1.** $`J_{-1}`$ is contained in the Izumi class.

*Proof.* Let $`A\in J_{-1}`$ and $`v_g=A(g,0)`$. (E1) with $`h=0`$ gives $`A(0,g)=v_g`$. The symmetry gives $`v_g=A(0,-g)=v_{-g}`$.
Let $`\hat v(\chi)=\sum_gv_g\chi(g)`$. It is even in $`\chi`$. (E3) with $`k=0`$ reads $`\sum_rv_{h+r}v_r=\delta_h-a`$, so $`\hat v(\chi)^2=1`$ for $`\chi\ne1`$. (E2) gives $`\hat v(1)=-a`$.
(C) with $`g=h=k=0`$ reads $`\sum_mv_m^2v_{m+l}=v_l^2-a`$. With $`w_g=v_g^2`$, which is even, the transform at $`\chi\neq1`$ is $`\hat w(\chi)\hat v(\chi)=\hat w(\chi)`$.
Suppose $`\hat v(\chi)=-1`$ for some $`\chi\ne1`$. Then $`\hat w(\chi)=0`$. On the other hand $`N\hat w(\chi)=\sum_\psi\hat v(\psi)\hat v(\chi\psi^{-1})`$. The two terms with $`\psi\in\{1,\chi\}`$ give $`2(-a)(-1)=2a`$, and
all other terms are $`\pm1`$. So $`2a`$ is an integer, which contradicts the irrationality of $`a`$. Hence $`\hat v(\chi)=1`$ for all $`\chi\ne1`$ and $`v_g=\delta_g-(1+a)/N`$.
Since $`(1+a)(1-a)=1-a^2=Na`$, we have $`-(1+a)/N=-a/(1-a)=\theta`$. $`\square`$

**Lemma 3.2.** Let $`A`$ be in the Izumi class. Then $`A(g,0)=A(0,g)=A(g,g)=\theta`$ for $`g\ne0`$, and

```math
A(g,h)A(h,g)=\kappa\qquad\text{whenever } g,\ h,\ g-h\ne0 .
```

*Proof.* (E1) gives $`A(0,g)=A(g,0)`$ and $`A(g,g)=A(0,-g)`$. Let $`g\ne0`$ and use (C) for the pair $`(g,-g)`$:
$`\sum_mA(m,0)A(g,m+k)A(-g,m+l)=A(g+l,k)A(k-g,l)`$. Since $`A(m,0)=\delta_m+\theta`$, the left side is
$`A(g,k)A(-g,l)+\theta\sum_mA(g,m+k)A(-g,m+l)`$. By (E1) $`A(-g,m+l)=A(m+l+g,g)`$, so (E3) with column $`g\neq0`$ shows that the last sum is $`\delta_{k,\,l+g}`$.
Put $`k=l+g`$. Then $`A(g,l+g)A(-g,l)+\theta=A(l+g,l+g)A(l,l)`$. For $`l\ne0,-g`$ the right side is $`\theta^2`$, so $`A(g,l+g)A(-g,l)=\theta^2-\theta=\kappa`$.
Write $`h=l+g`$. (E1) gives $`A(h,g)=A(-g,h-g)=A(-g,l)`$, which proves the claim. $`\square`$

**Lemma 3.3.** The Izumi class is contained in $`J_{-1}`$.

*Proof.* Let $`g,h\ne0`$. Take (C) with $`k=0`$: $`\sum_mA(m,g+h)A(g,m)A(h,m+l)=(\delta_{l,-g}+\theta)A(h,l)`$. Multiply by $`A(t+l,h)`$ and sum over $`l`$. By (E3) with column $`h\ne0`$,
$`\sum_lA(t+l,h)A(h,m+l)=\delta_{t,m}`$ and $`\sum_lA(t+l,h)A(h,l)=\delta_t`$. So

```math
(R)\qquad A(t,g+h)A(g,t)=A(h,-g)A(t-g,h)+\theta\,\delta_t\qquad(g,h\ne0).
```

Define $`f:G\times G\to\mathbb C^\times`$ by $`f(x,y)=A(x,x+y)`$ if $`x,y,x+y\ne0`$, $`f(0,y)=f(x,0)=1`$, and $`f(x,-x)=\kappa`$ for $`x\ne0`$. By Lemma 3.2 the values are nonzero, because $`\kappa\neq0`$.

Claim: $`f(g,h+u)f(h,u)=f(g,h)f(g+h,u)`$ for all $`g,h,u`$.

- If $`g=0`$, $`h=0`$ or $`u=0`$, both sides agree at once.
- Let $`g,h,u,g+h,h+u,g+h+u\ne0`$ and $`t=g+h+u`$. By Lemma 3.2 $`A(t,g+h)=\kappa/A(g+h,t)=\kappa/f(g+h,u)`$ and $`A(t-g,h)=\kappa/A(h,h+u)=\kappa/f(h,u)`$.
  Also $`A(g,t)=f(g,h+u)`$, and (E1) gives $`A(h,-g)=A(g,g+h)=f(g,h)`$. Now (R) is the claim.
- Let $`g,h,u\ne0`$, $`g+h=0`$, $`h+u\ne0`$. The claim is $`f(g,u-g)f(-g,u)=\kappa`$, that is $`A(g,u)A(-g,u-g)=\kappa`$. Since $`A(-g,u-g)=A(u,g)`$ by (E1), this is Lemma 3.2.
- Let $`g,h,u\ne0`$, $`h+u=0`$, $`g+h\ne0`$. The claim is $`\kappa=f(g,h)f(g+h,-h)=A(g,g+h)A(g+h,g)`$, which is Lemma 3.2.
- Let $`g,h,u\ne0`$, $`g+h=0=h+u`$. Then $`u=g`$ and both sides are $`\kappa`$.
- Let $`g,h,u\ne0`$, $`g+h+u=0`$. Then $`g+h=-u\neq0`$ and $`h+u=-g\neq0`$. The claim is $`\kappa f(h,u)=f(g,h)\kappa`$, that is $`A(h,-g)=A(g,g+h)`$, which is (E1).

These cases are exhaustive. So $`f`$ is a 2-cocycle of $`\mathbb Z_N`$ with values in $`\mathbb C^\times`$ (trivial action). $`H^2(\mathbb Z_N,\mathbb C^\times)=0`$, so $`f(x,y)=z_xz_y/z_{x+y}`$ for some $`z`$. In particular $`f(x,y)=f(y,x)`$.
For $`x,y,x+y\ne0`$ this says $`A(x,x+y)=A(y,x+y)`$. By (E1) $`A(y,x+y)=A(-x-y,-x)`$. With $`g=x`$ and $`h=x+y`$ we obtain $`A(g,h)=A(-h,-g)`$ whenever $`g,h,g-h\ne0`$.
If $`g=0`$, $`h=0`$ or $`g=h`$, both sides are equal by the boundary values ($`\theta`$, or $`1+\theta`$ at $`g=h=0`$). So $`A\in J_{-1}`$. $`\square`$

Lemmas 3.1, 3.3 and 2.2 (with $`H=G`$ and $`e=1`$) and Fact 2.1 prove statement 2 of the Theorem. Statement 1 is Section 1.

## 4. The classes $`J_e`$ are pairwise disjoint

**Proposition 4.1.** $`J_e\cap J_{e'}=\emptyset`$ for $`e\ne e'`$.

*Proof.* Suppose $`B\in J_e\cap J_{e'}`$. Let $`H`$ be the Hall subgroup on which $`e=+1`$, so $`e\eta_H=-1`$. By Lemma 2.2 the matrix $`A=P_H^{-1}B`$ lies in $`J_{-1}\cap J_{e''}`$ with
$`e''=e'\eta_H\ne-1`$. Let $`L\neq0`$ be the Hall subgroup on which $`e''=+1`$. Then $`e''\eta_L=-1`$, so $`P_LA\in J_{-1}`$. By Lemma 3.1 both $`A`$ and $`P_LA`$ are in the Izumi class.

Write $`G=K'\oplus L`$. The entries of $`P_LA`$ in the row $`(P,u)`$ and the column $`(0,1)`$ are

```math
\delta_P\delta_{u,1}+\theta=\frac1{|L|}\sum_{y\in L}\overline{u(y/2)}\,c_P(y),\qquad c_P(y)=\sum_{x\in L}A(P+x,y).
```

Fourier inversion in $`u`$ gives $`c_P(y)=\delta_P+\theta|L|\delta_y`$. So for a fixed $`y\in L`$, $`y\ne0`$ (it exists because $`|L|\ge3`$),

```math
\sum_{x\in L}A(x,y)=1 .
```

The terms $`x=0`$ and $`x=y`$ are both $`\theta`$ by Lemma 3.2. For the other $`x\in L`$ the symmetry $`A\in J_{e''}`$ and $`e''=1`$ on $`L`$ give $`A(x,y)=A(y,x)`$, and Lemma 3.2 gives $`A(x,y)^2=\kappa`$.
So $`1-2\theta=m\sqrt\kappa`$ with an integer $`m`$ and a fixed square root. Squaring, and using $`1-2\theta=(d+1)/(d-1)`$ and $`\kappa=d/(d-1)^2`$, we get

```math
m^2d=(d+1)^2=d^2+2d+1=(N+2)d+2,\qquad\text{so}\qquad(m^2-N-2)\,d=2 .
```

This is impossible because $`d`$ is irrational. $`\square`$

**Proposition 4.2.** All $`J_e`$ have the same finite size, and they are nonempty for each of $`d=d_+`$ and $`d=d_-`$.

*Proof.* Every $`e`$ is $`-\eta_H`$ for one Hall subgroup $`H`$, and $`P_H:J_{-1}\to J_{-\eta_H}`$ is a bijection (Lemma 2.2). The number of HI matrices is finite [GSY, Remark 2.6].
For $`d=d_-`$ the double-sine matrix of [GSY, Theorem 3.1] is an HI matrix of Izumi type, so it lies in $`J_{-1}`$ by Lemma 3.3.
Its entries are algebraic [GSY, Remark 2.6]. Apply a field automorphism of $`\overline{\mathbb Q}`$ that sends $`\sqrt{N^2+4}`$ to its negative. The equations (E1), (C) and the symmetry are preserved, and $`d_-`$ becomes $`d_+`$. So $`J_{-1}`$ is nonempty for $`d_+`$ too. $`\square`$

*Remark 4.3 (a second source for existence at $`N=15`$).* For $`N=15`$ the classification of Huang and Lin gives 48 $`S_4`$ solutions, 24 for each value of $`d`$ [HL, Theorem 5.2(i)]. So $`J_1`$ is nonempty for both $`d`$, and by Lemma 2.2 every $`J_e`$ is.
Thus the counterexample at $`\mathbb Z_{15}`$ does not need the double-sine construction of [GSY].

This proves statement 3.

## 5. Consequences

**Statement 4.** Let $`\omega\ge2`$. Choose $`e\ne\pm1`$ with $`e^2=1`$. Take $`B\in J_e`$. By Proposition 4.1 $`B\notin J_1`$, so $`B`$ is strict $`A_4`$. Its $`G`$-gauging is in $`J_{-e}`$ and $`-e\neq1`$, so it is strict $`A_4`$ too.
In concrete terms: $`B=P_HA`$ for an Izumi matrix $`A`$ and a Hall subgroup $`H\ne0,G`$, and its gauging is a relabelling of $`P_KA`$ [GSY, Lemma E.17].
All $`J_e`$ with $`e\ne1`$ are strict $`A_4`$, pairwise disjoint and of size $`|J_1|`$. This gives $`|\text{strict }A_4|\ge(2^\omega-1)|J_1|\ge3|J_1|\gt |J_1|`$.
For categories: a unit $`u=(u_K,u_H)`$ acting on $`A`$ corresponds to the unit $`(u_K,u_H^{-1})`$ acting on $`P_HA`$, by substitution in the sum. So $`P_H`$ induces a bijection of orbits of units, and Fact 1.5 turns this into the
same inequality for equivalence classes of categories. $`\square`$

**Statement 5.** $`\mathcal C(A)`$ is unitary if and only if $`d=d_+`$ and $`A`$ is Hermitian [EG, Theorem 2(c)]. $`P_H`$ preserves this [GSY, Corollary E.15].
So $`P_H`$ is a bijection between the unitary parts of $`J_{-1}`$ and $`J_{-\eta_H}`$, and the argument above applies whenever the unitary part of $`J_{-1}`$ is nonempty. [GSY, Table 1] lists
unitary Izumi categories for $`N=15,21,33,35,39`$. Their existence is taken from that table. The checker confirms for each of its 20 rows at these orders that the printed digits satisfy all equations (E1) and (C) up to the printed accuracy. For $`N=15`$ there are three of them up to equivalence, each with 8 relabellings. This gives 24 unitary $`S_4`$ solutions (the number found in [HL, Theorem 5.2(i)])
and at least 72 unitary strict-$`A_4`$ solutions. $`\square`$

**Corollary 5.1.** For every odd $`N\ge3`$ the following are equivalent. (a) Gauging $`G`$ carries the strict-$`A_4`$ class onto the $`S_4`$ class. (b) Every strict-$`A_4`$ solution is of Izumi type. (c) The two classes have equally many solutions.

*Proof.* Gauging is an involution on solutions and maps $`J_1`$ onto $`J_{-1}`$, which is contained in the strict class. So (a) says that the strict class equals $`J_{-1}`$, which is (b). Since $`|J_{-1}|=|J_1|`$ is finite, (b) and (c) are equivalent. $`\square`$

For $`N=3,5,7,9`$ the counts in [HL, Theorems 5.1 and 5.2] are $`8,16,24,48`$ transparent solutions with $`4,8,12,24`$ of them $`S_4`$. So (c) holds, and the correspondence holds there. By statement 4 it fails for every odd $`N`$ with
at least two prime divisors. Open: the prime powers $`N\ge11`$, where it is equivalent to the statement that $`J_1\cup J_{-1}`$ contains all solutions.

## 6. What is known and what is new

Known: the Hall transform and its bimodule interpretation, the full transform as an involution, and the exchange of $`P_HA`$ and $`P_KA`$ ([GSY], Theorem 4.2, Corollary E.16, Lemma E.17).
For unitary Izumi matrices [GSY, Lemma E.22], based on [EG, Section 7.2], gives $`A(x,y)=\gamma z_xz_{y-x}\overline{z_y}`$ for $`y\ne0`$ with $`z_{-g}=\overline{z_g}`$. For $`x,y\neq0`$ this implies $`A(-y,-x)=\gamma\,\overline{z_y}\,z_{y-x}\,z_x=A(x,y)`$, so the unitary case of Lemma 3.3 follows from it.
That a nontrivial Hall dual of a unitary Izumi category has no algebra on $`1\oplus W`$, so that it is not of Izumi type, is [GSY, Theorem E.23]. Its proof uses the subgroup sum $`\sum_{x\in L}A(x,y)=1`$ [GSY, (E.40)], which also occurs in Proposition 4.1. Together with Lemma 2.2 that theorem gives the disjointness of the classes $`J_e`$ in the unitary case.
The proofs here are independent of Lemma E.22 and Theorem E.23 and need no unitarity.
None of these sources relates the transforms to the $`A_4/S_4`$ division. [H, Section 1] says of Huang and Lin that "their proposed correspondence for arbitrary $`G`$ is conjectural".

New: the negative answer for every odd $`N`$ that is not a prime power, the rule of Lemma 2.2, the disjointness of the classes $`J_e`$ and the resulting count, the equality of the Izumi class with $`J_{-1}`$ without a unitarity assumption
(so the correspondence is true for all odd $`N`$ when "strict $`A_4`$" is replaced by "Izumi type"), and Corollary 5.1.
