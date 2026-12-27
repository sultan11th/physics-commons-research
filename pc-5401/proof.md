# The iterated Copy Lemma has a consequence that no single GMAXE instance certifies

## 0. Setting and result

A polymatroid is a pair $`(h,E)`$ with $`h`$ normalized, monotone and submodular on subsets of $`E`$. We write $`I(X,Y|D)`$ (with a comma between the two arguments) for $`h(XD)+h(YD)-h(XYD)-h(D)`$.

**GMAXE instance.** A finite set $`M`$, a surjection $`\varphi:M\to N`$ and a finite family $`\mathcal T`$ of transversals ($`\varphi`$ is bijective on each $`T\in\mathcal T`$). An *extension* of a polymatroid $`(f,N)`$ for this instance is a polymatroid $`(g,M)`$ such that

- (R) $`g(S)=f(\varphi(S))`$ for all $`S\subseteq T\in\mathcal T`$,
- (I) $`g(XZ)+g(YZ)=g(XYZ)+g(Z)`$ for every partition $`M=X\sqcup Y\sqcup Z`$ such that no $`T\in\mathcal T`$ meets both $`X`$ and $`Y`$.

A linear inequality on $`N`$ is certified by the instance if it follows from the Shannon inequalities on $`M`$ together with (R) and (I). So a certified inequality holds for every $`f`$ that has an extension for this instance.

**The matroid $`f`$.** $`N=\{A,B,C,a,b,c,o,p,q,r,s,t,u\}`$. The *lines* are

```math
ABpstu,\ oaA,\ obB,\ ocCs,\ abp,\ acqt,\ bcru,\ ACq,\ BCr .
```

Any two lines share at most one point. So $`f(S)=|S|`$ for $`|S|\le 2`$, $`f(S)=2`$ if $`|S|\ge3`$ and $`S`$ lies in a line, and $`f(S)=3`$ otherwise, is the rank function of a simple rank 3 matroid. The points $`p,q,r`$ are the three axis points of the triangles $`ABC`$, $`abc`$ in perspective from $`o`$. They are not collinear in $`f`$, so $`f`$ violates Desargues. Write $`L=ABpstu`$.

**The inequality (S).** For a polymatroid $`h`$ on $`N`$:

```math
2[h(c)+h(cL)-h(L)]+2[h(o)+h(CL)-h(L)]+[h(a)+h(qL)-h(L)]
```

```math
+[h(pqr)+h(aL)-h(L)-h(abp)+h(ab)]+4[h(cCq)+h(cL)-h(L)]+[h(cCr)+h(cL)-h(L)]
```

```math
\le 3[h(cCs)+h(ocs)-h(s)]+3[h(cqt)+h(act)-h(t)]+3[h(CqA)+h(oaA)-h(A)]
```

```math
+[h(cru)+h(bcu)-h(u)]+[h(CrB)+h(obB)-h(B)].
```

At $`f`$ the left side is $`2\cdot2+2\cdot2+2+4+4\cdot4+4=34`$ and the right side is $`9+9+9+3+3=33`$. So $`f`$ violates (S).

**Theorem 1.** (S) is certified by a chain of two Copy Lemma steps.

**Theorem 2.** Let $`f`$ be any simple rank 3 matroid on a finite set $`N`$. For every GMAXE instance $`(M,\varphi,\mathcal T)`$ there is an extension $`(g,M)`$ of $`f`$. It can be chosen to be a matroid.

**Corollary 3.** No single GMAXE instance certifies (S). Even all inequalities certified by all single GMAXE instances together do not imply (S). The answer to the question is no. Two copy steps are the least possible number.

*Proof of the corollary from Theorems 1 and 2.* By Theorem 2 the matroid $`f`$ satisfies every inequality certified by any single instance. It violates (S). One copy step over $`D`$ is a restriction of a full copy over $`D`$, and a full copy is the instance with two transversals that share exactly $`D`$. So one step does not certify (S) either. $`\square`$

Section 1 proves Theorem 1. Sections 2 to 6 prove Theorem 2.

## 1. The two copy steps (Theorem 1)

Let $`h`$ satisfy the hypotheses of the chain.

*Step 1.* Copy $`\{o,a,b,c\}`$ over $`L`$. This gives new elements $`o',a',b',c'`$. The map $`x'\mapsto x`$ that fixes $`L`$ preserves $`h`$ on $`o'a'b'c'L`$, and $`I(o'a'b'c',oabcCqr\,|\,L)=0`$.

*Step 2.* Copy $`\{a',q\}`$ over $`\{c,c',o',C\}`$. This gives $`a'',q''`$. The map $`a''\mapsto a',\ q''\mapsto q`$ that fixes $`cc'o'C`$ preserves $`h`$, and $`a''q''`$ is conditionally independent of the other old elements given $`cc'o'C`$.

Put $`U=cc'`$, $`V=o'C`$, $`W=a'q`$, $`X=b'r`$.

**Step 2 gives the Zhang-Yeung inequality**

```math
2I(U,V)\le I(W,X)+I(W,UV)+3I(U,V|W)+I(U,V|X).
```

In entropies this is

```math
2h(U)+2h(V)+h(W)+h(WX)+4h(UVW)+h(UVX)\le 3h(UV)+3h(UW)+3h(VW)+h(UX)+h(VX).\quad(1)
```

With $`Y=a''q''`$ the difference of the two sides of the first form is the sum of the following eleven terms, each with coefficient 1, plus a combination of the equalities of step 2:
$`I(U,V|WY)`$, $`I(U,V|XY)`$, $`I(U,Y|VWX)`$, $`I(V,Y|WX)`$, $`I(W,X|Y)`$, $`I(W,Y|U)`$, $`I(W,Y|V)`$, $`I(W,Y|UVX)`$, $`I(X,Y|U)`$, $`I(X,Y|V)`$, $`I(X,Y|UVW)`$.
The equalities used are $`h(Y)=h(W)`$, $`h(UY)=h(UW)`$, $`h(VY)=h(VW)`$, $`h(UVY)=h(UVW)`$ and $`I(Y,WX|UV)=0`$. The exact identity is part of `certificate.json`.

**Lower bounds from step 1.**

- For $`x\in\{o,a,b,c\}`$ and $`y\in\{c,C,q\}`$: $`h(x'y)=h(x')+h(y)-I(x',y)`$ and $`I(x',y)\le I(y,x'L)=I(y,L)+I(y,x'|L)=I(y,L)=h(y)+h(L)-h(yL)`$. So $`h(x'y)\ge h(x)+h(yL)-h(L)`$. This bounds $`h(U)`$, $`h(V)`$, $`h(W)`$ below by the first three brackets of (S).
- For $`x\in\{o,a,b,c\}`$ and $`S\subseteq N`$: $`h(x'|S)\ge h(x'|SL)=h(x'|L)=h(xL)-h(L)`$. The first equality holds because $`x'`$ is independent of $`N\setminus L`$ given $`L`$. Hence $`h(UVW)\ge h(cCq)+h(c'|cCq)\ge h(cCq)+h(cL)-h(L)`$ and $`h(UVX)\ge h(cCr)+h(cL)-h(L)`$.
- $`h(WX)=h(a'b'qr)\ge h(a'b'pqr)-h(p|a'b')\ge h(pqr)+h(a'|pqr)-h(abp)+h(ab)\ge h(pqr)+h(aL)-h(L)-h(abp)+h(ab)`$. Here $`h(p|a'b')=h(abp)-h(ab)`$ because $`p\in L`$.

**Upper bounds from step 1.** Submodularity gives $`h(PQ)\le h(Ps)+h(Qs)-h(s)`$ for sets $`P,Q`$ and an element $`s`$. With $`s,t,A,u,B\in L`$ and the isomorphism of step 1:

- $`h(UV)\le h(cCs)+h(ocs)-h(s)`$ and $`h(UW)\le h(cqt)+h(act)-h(t)`$,
- $`h(VW)\le h(CqA)+h(oaA)-h(A)`$, $`h(UX)\le h(cru)+h(bcu)-h(u)`$ and $`h(VX)\le h(CrB)+h(obB)-h(B)`$.

Insert all bounds into (1). The result is (S). $`\square`$

The file `certificate.json` contains the whole derivation as one integer identity: 40 terms $`I(\cdot,\cdot|\cdot)\ge 0`$ with positive integer coefficients and 18 copy equalities. The checker verifies the identity and verifies that each equality belongs to one of the two copy steps.

## 2. Reduction to instances whose overlaps are flats

From here on $`f`$ is a simple rank 3 matroid on $`N`$ with closure $`\mathrm{cl}_f`$. If an element of $`M`$ lies in no transversal, give it rank 0 and delete it. Conditions (R) and (I) are not affected. If $`\mathcal T`$ is empty take $`g=0`$. So let $`M=\bigcup\mathcal T`$. Let $`G`$ be the graph on $`M`$ in which two elements are adjacent if some $`T\in\mathcal T`$ contains both. A partition $`X\sqcup Y\sqcup Z`$ is as in (I) exactly if $`G`$ has no edge between $`X`$ and $`Y`$. We call it a *separation*, and we call $`Z`$ a *separator* if both $`X`$ and $`Y`$ can be chosen nonempty.

**Lemma 1.** Let $`T,T'\in\mathcal T`$, $`S\subseteq T\cap T'`$, $`p\in T`$, $`p'\in T'`$, $`p\ne p'`$, $`\varphi(p)=\varphi(p')\in\mathrm{cl}_f(\varphi(S))`$. Let $`M_1`$ arise from $`M`$ by merging $`p`$ and $`p'`$, with the induced map $`\varphi_1`$ and the induced family $`\mathcal T_1`$. If $`f`$ has an extension $`g_1`$ for $`(M_1,\varphi_1,\mathcal T_1)`$, then its pullback $`g`$ along $`\pi:M\to M_1`$ is an extension for $`(M,\varphi,\mathcal T)`$.

*Proof.* No transversal contains both $`p`$ and $`p'`$, so the images are transversals and (R) holds for $`g`$. Let $`X\sqcup Y\sqcup Z`$ be a separation of $`G`$.
Case 1: $`p`$ and $`p'`$ both lie in $`X\cup Z`$, or both in $`Y\cup Z`$. If exactly one of them lies in $`Z`$, move the other one to $`Z`$. This changes none of the images under $`\pi`$ of $`XZ`$, $`YZ`$, $`Z`$ and $`M`$. Now the images of the three parts are disjoint, and they form a separation of the graph of $`\mathcal T_1`$. So the equality in (I) holds for $`g_1`$ and hence for $`g`$.
Case 2: $`p\in X`$ and $`p'\in Y`$ (or the reverse). Every $`s\in S`$ is adjacent or equal to $`p`$, and adjacent or equal to $`p'`$. An element of $`X`$ is not adjacent to $`p'\in Y`$, and an element of $`Y`$ is not adjacent to $`p\in X`$. Also $`p\notin S`$, since otherwise $`p\in T'`$ and $`\varphi(p)=\varphi(p')`$ would give $`p=p'`$, and $`p'\notin S`$ in the same way. So $`S\subseteq Z`$. By (R), $`g(Sp)=g(S)=g(Sp')`$. So $`p`$ and $`p'`$ have rank 0 over $`Z`$, and adding them to $`Z`$, $`XZ`$ or $`YZ`$ does not change $`g`$. The parts $`X\setminus p`$, $`Y\setminus p'`$, $`Z\cup\{p,p'\}`$ form a separation to which Case 1 applies. $`\square`$

Each merging lowers $`|M|`$. After finitely many steps no merging is possible. Then for distinct $`T,T'\in\mathcal T`$ the set $`\varphi(T\cap T')`$ is a flat of $`f`$, and it has rank at most 2 (if it spans $`N`$, then $`T=T'`$). From now on assume this.

**The linear space $`g_0`$.** A *real line* is a set $`\ell\subseteq T\in\mathcal T`$ such that $`\varphi(\ell)`$ is a line of $`f`$ with at least 3 points. Two different real lines $`\ell\subseteq T`$, $`\ell'\subseteq T'`$ share at most one element. This is clear if $`T=T'`$. If $`T\ne T'`$ and they share two elements, then the flat $`\varphi(T\cap T')`$ has rank 2 and contains two points of both $`\varphi(\ell)`$ and $`\varphi(\ell')`$, so it equals both, and $`\ell=T\cap T'=\ell'`$. Hence $`g_0(S)=|S|`$ for $`|S|\le2`$, $`g_0(S)=2`$ if $`|S|\ge 3`$ and $`S`$ lies in a real line, and $`g_0(S)=3`$ otherwise, is the rank function of a simple matroid on $`M`$ (of rank 3, since $`T`$ has rank 3). For $`S\subseteq T`$ we have $`g_0(S)=f(\varphi(S))`$: if $`S`$ lies in a real line $`\ell'`$, then $`\varphi(S)`$ lies in the line $`\varphi(\ell')`$, and conversely.

Call $`D\subseteq M`$ *low* if $`g_0(D)\le2`$. So $`D`$ is low exactly if $`|D|\le2`$ or $`D`$ lies in a real line. Real lines are cliques of $`G`$. In particular:

(2) If three elements of $`M`$ are collinear in $`g_0`$, then they are pairwise adjacent in $`G`$.

## 3. The decomposition tree

We build a tree whose nodes $`W`$ carry a set $`V_W\subseteq M`$ and a graph $`H_W`$ on $`V_W`$, and whose edges $`e`$ carry a low set $`D_e`$. Start with one node with $`V=M`$, $`H=G`$. If some $`H_W`$ has a low separator, choose a low separator $`D`$ of $`H_W`$ of smallest size. Let $`V_W\setminus D=A\sqcup A'`$ with $`A,A'`$ nonempty and no edge of $`H_W`$ between them. Replace $`W`$ by two nodes with sets $`V_1=A\cup D`$, $`V_2=A'\cup D`$ and graphs $`H_i=H_W[V_i]`$ plus all edges inside $`D`$. Join them by a tree edge $`e`$ with $`D_e=D`$. A former tree edge $`e'`$ at $`W`$ has $`D_{e'}`$ a clique in $`H_W`$, so $`D_{e'}`$ lies in $`V_1`$ or in $`V_2`$. Attach $`e'`$ to such a node. The process stops because the sets get smaller. Pairs that are adjacent in $`H_W`$ but not in $`G`$ are called *virtual*.

**Lemma 2.** At the end the following hold.

(a) If the removal of an edge $`e`$ splits the tree into parts $`S,S'`$, and $`M_S`$ is the union of $`V_W`$ over $`W\in S`$, then $`M_S\cap M_{S'}=D_e`$, and $`D_e`$ lies in the two sets $`V_W`$ at the ends of $`e`$.
(b) Each $`T\in\mathcal T`$ lies in some $`V_W`$. The graph $`H_W`$ contains $`G[V_W]`$.
(c) No $`H_W`$ has a low separator.
(d) If $`\{x,y\}`$ is a virtual pair of $`H_W`$, then $`D_e=\{x,y\}`$ for some tree edge $`e`$ at $`W`$.
(e) If $`H_W`$ has a virtual pair, then $`|V_W|\ge3`$.

*Proof.* (a) holds by induction over the steps. (b) A clique of $`H_W`$ lies in $`V_1`$ or in $`V_2`$, and it stays a clique. (c) is the stopping rule.
(d) Edges inside $`D`$ that are new are virtual only if $`|D|=2`$, because sets $`D`$ with $`|D|\ge3`$ lie in real lines. So a virtual pair is created as $`D_e`$. Suppose $`\{x,y\}`$ is virtual in $`H_W`$, is equal to $`D_{e'}`$ for a tree edge $`e'`$ at $`W`$, and lies in $`V_1`$ after a step while $`e'`$ is attached to $`V_2`$. Then $`\{x,y\}\subseteq V_1\cap V_2=D`$. If $`|D|\ge3`$, then $`x,y`$ lie in a real line and are adjacent in $`G`$, which is false. So $`D=\{x,y\}=D_e`$ for the new edge $`e`$ at both new nodes.
(e) First, a separator $`S`$ of $`H_1`$ is a separator of $`H_W`$. Indeed $`D\setminus S`$ is a clique of $`H_1`$, so some component $`C`$ of $`H_1-S`$ is disjoint from $`D`$. Then $`C\subseteq A`$, all neighbours of $`C`$ in $`H_W`$ lie in $`V_1`$, hence in $`C\cup S`$, and $`V_1\setminus(S\cup C)`$ is nonempty. Now let a virtual pair be created at a step with $`D=\{x,y\}`$. Since $`D`$ was a low separator of smallest size, $`H_W`$ has no separator of size at most 1. By the first remark this holds for all graphs that arise from it. So all later separators used there have size at least 2, and each new node has at least $`2+1`$ elements. $`\square`$

## 4. The pieces and the gluing lemma

All matroids here are simple, have finite rank, and may have an infinite ground set. For flats $`F,F'`$ write $`F\vee F'`$ for the closure of the union. A matroid is *modular* if $`r(F)+r(F')=r(F\vee F')+r(F\cap F')`$ for all flats. Its flats then satisfy the modular law $`(F\vee q)\cap L=(F\cap L)\vee q`$ for $`q\subseteq L`$. Matroids of rank at most 2 and projective planes are modular.

Lemmas 3 and 4 are classical in substance and are not claimed as new. Lemma 3 is a variant of the free extension of M. Hall (Projective Planes, 1943), described in Definition 2.6 of arXiv:1811.03351. We add extra points only to make all lines infinite. The gluing in Lemma 4 is the generalized parallel connection (modular sum) of Brylawski (Modular constructions for combinatorial geometries, 1975), stated as 3.1 in arXiv:1304.6448, applied along a tree. We read these two arXiv papers and not the originals. Full proofs are given because we need infinite ground sets and the formula with $`\delta_S`$.

**Lemma 3 (free completion).** Every finite simple matroid of rank 3 is the restriction of a projective plane (as a rank 3 matroid) with countably many points in which every line is infinite.

*Proof.* Let $`P_0`$ be the given matroid, seen as a linear space (any two points on exactly one line). Given a linear space $`P_n`$, add one new point to each line, and add for each pair of disjoint lines one new point that lies on both. Every pair of points that is not yet on a common line becomes a new line with 2 points. Two old lines still share at most one point, so $`P_{n+1}`$ is a linear space, and three points of $`P_n`$ are collinear in $`P_{n+1}`$ exactly if they are in $`P_n`$. In the union of all $`P_n`$ any two lines meet, all lines are infinite, and the points of $`P_0`$ are not all collinear. $`\square`$

**The piece $`P_W`$.** For each node $`W`$ let $`P_W`$ be the following modular matroid.

- If $`V_W`$ is low: a single point if $`|V_W|=1`$, otherwise a countably infinite line (rank 2, any two points independent) that contains $`V_W`$.
- If $`|V_W|=3`$, $`V_W`$ is not low, and $`V_W`$ lies in no $`T\in\mathcal T`$: also a countably infinite line that contains $`V_W`$. Such a node is called a *triangle*. **The three points are made collinear although $`g_0(V_W)=3`$.**
- Otherwise: a projective plane as in Lemma 3 that contains $`g_0`$ restricted to $`V_W`$.

In all cases $`V_W`$ spans $`P_W`$. For a tree edge $`e`$ at $`W`$ the set $`D_e`$ spans in $`P_W`$ a flat of rank $`g_0(D_e)`$, which is $`\emptyset`$, a point or an infinite line. For the two ends of $`e`$ we identify these two flats by a bijection that fixes $`D_e`$ pointwise. The common flat is called $`L_e`$. The bijections are chosen in Section 5. Let $`E_S`$ be the union of the $`P_W`$ over a subtree $`S`$ after these identifications, and $`E`$ the union over the whole tree. If a leaf $`W`$ with edge $`e`$ is added to $`S`$, then $`E_S\cap P_W=L_e`$. Consequently a point of $`P_W\cap P_{W'}`$ lies on $`L_e`$ for all edges $`e`$ of the path from $`W`$ to $`W'`$.

Call $`B\subseteq E_S`$ *locally closed* if $`B\cap P_W`$ is a flat of $`P_W`$ for all $`W\in S`$. Define

```math
\delta_S(B)=\sum_{W\in S}r(B\cap P_W)-\sum_{e\text{ in }S}r(B\cap L_e),\qquad r_S(A)=\min\{\delta_S(B):A\subseteq B\subseteq E_S,\ B\text{ locally closed}\}.
```

**Lemma 4.** $`r_S`$ is the rank function of a simple matroid on $`E_S`$. It restricts to $`r_{S_1}`$ for every subtree $`S_1`$ of $`S`$, and to the given matroid on each $`P_W`$. Every flat of $`P_W`$ is a flat of $`r_S`$. If $`B`$ is a flat of $`r_S`$, then $`r_S(B)=\delta_S(B)`$.

*Proof.* Induction on the number of nodes. The case of one node is clear. Let $`W`$ be a leaf of $`S`$ with edge $`e`$, let $`S_1=S-W`$, $`E'=E_{S_1}`$, $`r'=r_{S_1}`$, $`P=P_W`$, $`L=L_e`$. By induction $`L`$ is a flat of $`r'`$. Call $`B\subseteq E'\cup P`$ *admissible* if $`B_1=B\cap E'`$ is a flat of $`r'`$ and $`F=B\cap P`$ is a flat of $`P`$. Then $`B_1\cap L=F\cap L`$. Put $`\delta(B)=r'(B_1)+r(F)-r(F\cap L)`$ and $`\rho(A)=\min\{\delta(B):A\subseteq B\text{ admissible}\}`$. All values are nonnegative integers, so the minimum exists.

*Submodularity.* Let $`B,B'`$ be admissible with parts $`B_1,F`$ and $`B_1',F'`$. Put $`p=F\cap L`$ and $`p'=F'\cap L`$. Let $`K=F\vee F'`$ in $`P`$, $`k=K\cap L`$, $`J_1=\mathrm{cl}_{r'}(B_1\cup B_1'\cup k)`$, $`q=J_1\cap L`$ and $`J_P=K\vee q`$. Since $`k\subseteq q\subseteq L`$, the modular law gives $`J_P\cap L=k\vee q=q`$. So $`J=J_1\cup J_P`$ is admissible and contains $`B\cup B'`$. By modularity of $`P`$ and $`K\cap q=k`$,

```math
\delta(J)=r'(J_1)+r(K)+r(q)-r(k)-r(q)=r'(J_1)+r(K)-r(k).
```

The flat $`\mathrm{cl}_{r'}(B_1\cup B_1')`$ contains $`p\vee p'\subseteq k`$, so $`r'(J_1)\le r'(B_1\cup B_1')+r(k)-r(p\vee p')`$. The set $`B\cap B'`$ is admissible with $`\delta(B\cap B')=r'(B_1\cap B_1')+r(F\cap F')-r(p\cap p')`$. Add up and use $`r(K)+r(F\cap F')=r(F)+r(F')`$ and $`r(p\vee p')+r(p\cap p')=r(p)+r(p')`$:

```math
\delta(J)+\delta(B\cap B')\le r'(B_1\cup B_1')+r'(B_1\cap B_1')+r(F)+r(F')-r(p)-r(p')\le\delta(B)+\delta(B').
```

If $`B,B'`$ attain $`\rho(A),\rho(A')`$, then $`\rho(A\cup A')+\rho(A\cap A')\le\delta(J)+\delta(B\cap B')\le\rho(A)+\rho(A')`$. Clearly $`\rho`$ is monotone.

*Restrictions.* Let $`A\subseteq E'`$. For admissible $`B\supseteq A`$ we have $`\delta(B)\ge r'(B_1)\ge r'(A)`$. Equality holds for $`B_1=\mathrm{cl}_{r'}(A)`$, $`F=B_1\cap L`$. (Here $`F`$ is a flat of $`P`$ because all flats of the rank at most 2 matroid $`L`$ are flats of $`P`$.) Let $`A\subseteq P`$. Then $`\delta(B)\ge r(F)\ge r(A)`$ with equality for $`F=\mathrm{cl}_P(A)`$, $`B_1=F\cap L`$, which is a flat of $`r'`$ because $`L`$ is one. So $`\rho`$ restricts to $`r'`$ and to $`r`$. In particular $`\rho(\emptyset)=0`$ and single elements have rank 1, so $`\rho`$ is a matroid rank function. It is simple: two elements of $`E'`$ or of $`P`$ have rank 2, and if $`v\in E'\setminus L`$, $`w\in P\setminus L`$ and $`\rho(vw)=1`$, then the flat spanned by $`v`$ contains $`w`$, which contradicts the next paragraph.

*Flats.* Let $`B`$ be a flat of $`\rho`$ and $`\rho(B)=\delta(B^*)`$ with $`B^*\supseteq B`$ admissible. Then $`\rho(B^*)\le\delta(B^*)=\rho(B)`$, so $`B^*=B`$. Hence $`B`$ is admissible and $`\rho(B)=\delta(B)`$. Let $`F_0\subseteq E'`$ be a flat of $`r'`$ and $`B=\mathrm{cl}_\rho(F_0)`$. Then $`B\cap E'=F_0`$ and $`r'(F_0)=\rho(B)=r'(F_0)+r(F)-r(F\cap L)`$. So $`F=F\cap L\subseteq F_0`$ and $`B=F_0`$. In the same way each flat of $`P`$ is a flat of $`\rho`$.

*$`\rho=r_S`$.* For locally closed $`B`$ submodularity and the induction hypothesis give $`\rho(B)\le\rho(B_1)+\rho(F)-\rho(B\cap L)\le\delta_{S_1}(B_1)+r(F)-r(B\cap L)=\delta_S(B)`$. If $`B`$ is a flat of $`\rho`$, then $`B_1`$ is a flat of $`r'`$, so $`\rho(B)=\delta(B)=\delta_{S_1}(B_1)+r(F)-r(B\cap L)=\delta_S(B)`$, and $`B`$ is locally closed. So $`\rho(A)=\min\delta_S(B)=r_S(A)`$. This formula does not depend on the leaf chosen, so $`r_S`$ restricts to $`r_{S-W}`$ for every leaf $`W`$ and hence to every subtree. $`\square`$

## 5. Generic identification

Root the tree at some node. Treat the nodes from the bottom to the top. When a node $`W'`$ is treated, the subtrees below its children are complete, and they are attached to $`W'`$ one after another. Consider the moment when the edge $`e`$ from a child $`W`$ to $`W'`$ is glued. On one side is the complete subtree $`S_e`$ below and including $`W`$. On the other side is the tree $`C_e`$ that consists of $`W'`$ and the subtrees attached to $`W'`$ before. For $`S\in\{S_e,C_e\}`$ and $`D_e`$ of rank 2 let

```math
Q_S=\{t\in L_e:\ \mathrm{cl}_S(A)\cap L_e=\{t\}\text{ for some }A\subseteq M_S\}.
```

This is a finite set because $`M_S`$ is finite. Since $`L_e`$ is infinite on both sides, we can choose the bijection such that it fixes $`D_e`$ and

(3) the identified line satisfies $`Q_{S_e}\cap Q_{C_e}\subseteq D_e`$.

If $`v\in M_{S_e}\setminus D_e`$ and $`v'\in M_{C_e}\setminus D_e`$ lie on $`L_e`$, then $`v\in Q_{S_e}`$ and $`v'\in Q_{C_e}`$, so they are not identified. With Lemma 2(a) this shows that $`M`$ is a subset of $`E`$: different elements of $`M`$ stay different. Let $`r`$ be the rank function of $`E`$ from Lemma 4 and let $`g`$ be its restriction to $`M`$.

**(R) holds.** Let $`T\in\mathcal T`$, $`T\subseteq V_W`$. Since $`g_0(T)=3`$, $`V_W`$ is not low, and $`W`$ is not a triangle (if $`|V_W|=3`$, then $`V_W=T`$). So $`P_W`$ is a plane that restricts to $`g_0`$ on $`V_W`$, and $`g(S)=g_0(S)=f(\varphi(S))`$ for $`S\subseteq T`$.

## 6. The Markov property (I)

Let $`M=X\sqcup Y\sqcup Z`$ be a separation of $`G`$ and $`B=\mathrm{cl}_E(Z)`$. For each subtree $`S`$ the set $`B\cap E_S`$ is a flat of $`r_S`$, so $`\mathrm{cl}_S(B\cap M_S)\subseteq B`$. Call a node $`W`$ *split* if $`V_W\setminus B`$ meets both $`X`$ and $`Y`$. Call a tree edge $`e`$ split if $`D_e\setminus B`$ meets both $`X`$ and $`Y`$.

**Lemma 5.** There is no split node.

*Proof.* Suppose there is one.

*(i) Split edges at a split node.* Let $`W`$ be split, $`R=V_W\cap B`$, $`A=(V_W\setminus B)\cap X`$, $`A'=(V_W\setminus B)\cap Y`$. Since $`V_W\not\subseteq B`$ the flat $`B\cap P_W`$ is not $`P_W`$. There is no edge of $`G`$ between $`A`$ and $`A'`$. Let $`\mathcal P`$ be the set of virtual pairs of $`H_W`$ between $`A`$ and $`A'`$. If $`e`$ is a split edge, then $`D_e`$ contains $`x\in X\setminus B`$ and $`y\in Y\setminus B`$, which are not adjacent in $`G`$. So $`D_e`$ is not in a real line and $`D_e=\{x,y\}`$. Both ends of $`e`$ are then split nodes, and $`D_e\in\mathcal P`$ at both ends. Conversely, by Lemma 2(d) each pair in $`\mathcal P`$ is $`D_e`$ for a split edge $`e`$ at $`W`$. For $`\pi\in\mathcal P`$ let $`L_\pi\subseteq P_W`$ be the line spanned by $`\pi`$. We have $`\pi\cap B=\emptyset`$, so $`L_\pi\not\subseteq B`$, and $`L_\pi\cap B`$ has at most one point. This point is not in $`\pi`$.

The set $`R`$ is low if $`P_W`$ is a plane (then $`R`$ lies on a line of $`P_W`$, so $`g_0(R)\le2`$) and if $`V_W`$ is low. If $`W`$ is a triangle, then $`|R|\le1`$. So $`R`$ is always low. By Lemma 2(c) $`R`$ does not separate $`A`$ from $`A'`$ in $`H_W`$, so $`\mathcal P\ne\emptyset`$. By Lemma 2(e) $`|V_W|\ge3`$. The set $`V_W`$ is not low, because a low set with at least 3 elements is a clique of $`G`$. So $`W`$ is a triangle, or $`P_W`$ is a plane. If $`P_W`$ is a plane, then $`|V_W|\ge4`$, because a set $`V_W`$ with 3 elements gives a plane only if it lies in some $`T`$, and then it is a clique of $`G`$.

*(ii) The local step.* Let $`W`$ be split and $`\pi_1\in\mathcal P`$. Suppose that for each $`\pi\in\mathcal P\setminus\{\pi_1\}`$ a point $`t_\pi\in L_\pi\cap B`$ is given, and that

(4) if $`P_W`$ is a plane, then $`t_\pi\notin L_{\pi'}`$ for all $`\pi\in\mathcal P\setminus\{\pi_1\}`$ and $`\pi'\in\mathcal P\setminus\{\pi\}`$.

Then the span in $`P_W`$ of $`R\cup\{t_\pi:\pi\ne\pi_1\}`$ meets $`L_{\pi_1}`$.

*Triangle.* All lines $`L_\pi`$ are equal to $`P_W`$. So it is enough that $`R\cup\{t_\pi:\pi\neq\pi_1\}`$ is not empty. If $`R=\emptyset`$, then one of $`A,A'`$ has two elements and the other has one. All three pairs are edges of $`H_W`$ by Lemma 2(c), since otherwise the third element is a low separator. So $`|\mathcal P|=2`$ and there is a point $`t_\pi`$ with $`\pi\ne\pi_1`$.

*Plane.* Then $`|V_W|\ge4`$. We show that the span has rank at least 2. As two lines of a plane meet, this is enough. Suppose the rank is at most 1. Then $`|R|\le1`$.
Case $`R=\{z\}`$. If there is $`\pi\ne\pi_1`$ in $`\mathcal P`$, then $`t_\pi=z`$, so $`z`$ lies on the line through the two points of $`\pi`$. By (2) the points of $`\pi`$ are adjacent in $`G`$, a contradiction. So $`\mathcal P=\{\pi_1\}`$, $`\pi_1=\{x,y\}`$ with $`x\in A`$, $`y\in A'`$. The low set $`\{z,x\}`$ does not separate, so $`A=\{x\}`$. In the same way $`A'=\{y\}`$. So $`|V_W|=3`$, a contradiction.
Case $`R=\emptyset`$. If $`|\mathcal P|=1`$, the same argument with $`\{x\}`$ and $`\{y\}`$ gives $`|V_W|=2`$, a contradiction. If $`|\mathcal P|=2`$, let $`\mathcal P=\{x_1y_1,x_2y_2\}`$ with $`x_i\in A`$, $`y_i\in A'`$. The low set $`\{x_1,x_2\}`$ does not separate, so $`A=\{x_1,x_2\}`$, and in the same way $`A'=\{y_1,y_2\}`$. Since $`|V_W|\ge4`$ these are four different elements. The set $`\{x_1,y_2\}`$ is low, and $`x_2`$ and $`y_1`$ are not adjacent in $`H_W`$. So $`\{x_1,y_2\}`$ is a low separator, a contradiction. If $`|\mathcal P|\ge3`$, there are $`\pi\ne\pi'`$ in $`\mathcal P\setminus\{\pi_1\}`$, and rank at most 1 gives $`t_\pi=t_{\pi'}\in L_{\pi'}`$. This contradicts (4).

*(iii) Going up.* Let $`K`$ be a component of the graph formed by the split nodes and the split edges. It is a subtree by (i). Let $`\rho`$ be its node closest to the root. For a node $`W\ne\rho`$ of $`K`$ the edge $`e_W`$ to its parent is in $`K`$. We claim

(5) for each $`W\in K`$, $`W\ne\rho`$, there is a point $`t_W\in L_{e_W}\cap\mathrm{cl}_{S}(B\cap M_{S})`$ with $`S=S_{e_W}`$.

This point lies in $`B`$. As $`L_{e_W}\not\subseteq B`$, it is the only point of this intersection. So $`t_W\in Q_{S}`$, and $`t_W\notin D_{e_W}`$.

First we note that (5) for children gives (4). Let $`W'`$ be a child of $`W`$ in $`K`$, $`e=e_{W'}`$, $`\pi=D_e`$, and set $`t_\pi=t_{W'}`$. (If several children give the same pair, all their points equal the unique point of $`L_\pi\cap B`$.) Let $`\pi'\in\mathcal P`$, $`\pi'\neq\pi`$, and let $`P_W`$ be a plane. The lines $`L_\pi`$ and $`L_{\pi'}`$ are different, since otherwise three elements of $`\pi\cup\pi'`$ are collinear in $`g_0`$, and by (2) the points of $`\pi`$ or of $`\pi'`$ are adjacent in $`G`$ (each of $`\pi`$, $`\pi'`$ has two elements, $`\pi\cup\pi'`$ has at least three elements on one real line, and all of $`\pi\cup\pi'`$ lies on this line). So they meet in one point $`w`$. The line $`L_{\pi'}`$ is a flat of $`E_{C_e}`$ and is spanned by $`\pi'\subseteq V_W\subseteq M_{C_e}`$. So $`w\in Q_{C_e}`$. If $`t_\pi=w`$, then (3) gives $`t_\pi\in D_e=\pi`$, a contradiction. So (4) holds.

Proof of (5) by induction from the leaves of $`K`$ upward. Let $`W\in K`$, $`W\ne\rho`$, and $`\pi_1=D_{e_W}`$. If a child edge $`e`$ of $`W`$ in $`K`$ also has $`D_e=\pi_1`$, then $`L_e=L_{e_W}`$, and the point of (5) for this child is also the point for $`W`$. Otherwise each $`\pi\in\mathcal P\setminus\{\pi_1\}`$ belongs by (i) to a child edge of $`W`$ in $`K`$, and we have the point $`t_\pi`$ from (5). By (ii) the span of $`R\cup\{t_\pi\}`$ meets $`L_{\pi_1}`$. This span lies in $`\mathrm{cl}_S(B\cap M_S)`$ for $`S=S_{e_W}`$. This proves (5).

*(iv) Contradiction at $`\rho`$.* By (i) $`\rho`$ has split edges, and all of them go to children. Let $`e`$ be the one that was glued last, $`\pi_1=D_e`$, and $`t`$ the point of (5) for this child. So $`t\in Q_{S_e}\setminus D_e`$. If another split child edge $`e'`$ has $`D_{e'}=\pi_1`$, let $`t'`$ be its point from (5). This edge was glued before $`e`$. Otherwise each $`\pi\in\mathcal P\setminus\{\pi_1\}`$ belongs to a child edge that was glued before $`e`$, and by (ii) there is a point $`t'`$ in $`L_e`$ and in the span of $`R\cup\{t_\pi:\pi\ne\pi_1\}`$. In both cases $`t'\in L_e\cap\mathrm{cl}_{C_e}(B\cap M_{C_e})\subseteq B`$. As $`L_e\not\subseteq B`$, $`t'`$ is the only point of this intersection. So $`t'\in Q_{C_e}`$ and $`t'\notin D_e`$. By (3) $`t\ne t'`$. So $`B`$ contains two points of $`L_e`$, hence $`L_e\subseteq B`$, a contradiction. $`\square`$

**End of the proof.** By Lemma 5 each node $`W`$ has a label: $`0`$ if $`V_W\subseteq B`$ (then $`P_W\subseteq B`$, because $`V_W`$ spans $`P_W`$), otherwise $`X`$ or $`Y`$ if the nonempty set $`V_W\setminus B`$ lies in $`X`$ or in $`Y`$. Let $`F_X(W)=P_W`$ if the label is $`X`$ or $`0`$, and $`F_X(W)=B\cap P_W`$ if the label is $`Y`$. Define $`F_Y(W)`$ with $`X`$ and $`Y`$ exchanged. Let $`e`$ be a tree edge with ends $`W,W'`$. If the labels are $`X`$ and $`Y`$, then $`D_e\setminus B\subseteq X\cap Y=\emptyset`$, so $`L_e\subseteq B`$. If one label is $`0`$, then $`L_e\subseteq B`$ as well. In all cases

```math
F_X(W)\cap L_e=F_X(W')\cap L_e,\quad F_Y(W)\cap L_e=F_Y(W')\cap L_e,
```

and these two flats are $`L_e`$ and $`B\cap L_e`$ in some order. A common point of $`P_W`$ and $`P_{W'}`$ lies on all $`L_e`$ of the path between them. So the set $`B_X=\bigcup_WF_X(W)`$ satisfies $`B_X\cap P_W=F_X(W)`$ for all $`W`$. It is locally closed. The same holds for $`B_Y`$. Each $`v\in X\setminus B`$ lies in some $`V_W`$, which has label $`X`$. So $`X\cup Z\subseteq B_X`$ and $`Y\cup Z\subseteq B_Y`$. Term by term

```math
\delta(B_X)+\delta(B_Y)=\sum_W[r(P_W)+r(B\cap P_W)]-\sum_e[r(L_e)+r(B\cap L_e)]=\delta(E)+\delta(B).
```

By Lemma 4, $`r(XZ)\le\delta(B_X)`$, $`r(YZ)\le\delta(B_Y)`$, $`\delta(B)=r(B)=r(Z)`$, and $`\delta(E)=r(E)=r(M)`$, since $`M`$ spans every $`P_W`$. So $`g(XZ)+g(YZ)\le g(M)+g(Z)`$. The opposite inequality is submodularity. This proves (I) and Theorem 2. $`\square`$

## 7. Remarks

1. *Why triangles must be lines.* Take vertices $`x,y,u,v,z`$ and copies of a rank 3 matroid through the pairs $`xu,xv,yu,yv,uv,xz,zy`$. The node $`\{x,y,z\}`$ hangs on the virtual pair $`xy`$ of the node $`\{x,y,u,v\}`$. If $`x,y,z`$ span a plane, the separator $`uvz`$ gives $`4+4`$ against $`4+3`$ on these five vertices. With $`x,y,z`$ on a line it gives $`3+3=3+3`$. The checker confirms both.
2. The proof of Theorem 2 uses rank 3 in two places: low sets of size at least 3 are cliques, and the pieces can be embedded in modular matroids.
3. (S) holds for all almost entropic polymatroids, as every consequence of the Copy Lemma. It is an equality for true Desargues configurations in general position. That the non-Desargues matroid is not almost entropic was known (arXiv:2306.15085, arXiv:2509.06302), and the idea to lift the planar configuration by one copy step is in Remark 19 of arXiv:2509.06302. New are the count of copy steps, the explicit inequality, Theorem 2 and the separation.
4. In the converse direction there is a partial result on the sister problem PC-5400 (Physics Commons issue 10012, accepted as a partial result): a finite copy tree of depth $`t`$ proves each fixed MAXE or GMAXE conclusion up to an additive slack of order $`1/t`$. The exact form with zero slack is open. Also not settled here: whether a separation exists on four variables, and the smallest possible base.
5. *Partial transversals.* Theorem 2 also holds if $`\varphi`$ is only injective on the sets $`T`$. Complete each $`T`$ to a full transversal by private new elements and take the extension $`g'`$ for the new instance. Its restriction to $`M`$ satisfies (R). Given a separation $`X\sqcup Y\sqcup Z`$ of $`M`$, each $`T`$ lies in $`X\cup Z`$ or in $`Y\cup Z`$. Add its new elements to $`X`$ or to $`Y`$ accordingly. This gives a separation $`X',Y',Z`$ of the new instance, and $`I(X,Y|Z)\le I(X',Y'|Z)=0`$.
