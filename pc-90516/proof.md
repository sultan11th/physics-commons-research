# No finite set of even interchange moments determines the number of triangles

Problem PC-90516 (from arXiv:2610.14373, Question 4, section 9.1). This file gives the full statements and proofs.
`verify.py` checks every numbered claim of the README by exact computation.

## 0. Setting and notation

A graph is a finite simple graph. For a graph $G$ on the sites $[n]=\{1,\dots,n\}$ with edge set $E$, let
$A_G=\sum_{\{i,j\}\in E}(i\,j)$ in the group algebra of $S_n$, acting in the regular representation. This is the
adjacency operator of the Cayley graph $\Gamma(G)$ of the source paper. Put

- $M_k(G)=\operatorname{tr}A_G^k$ (the moments of the source paper),
- $W_k(G)$ = the number of words $(e_1,\dots,e_k)\in E^k$ with $\tau_{e_1}\cdots\tau_{e_k}=\mathrm{id}$, where
  $\tau_e$ is the transposition of the edge $e$,
- $Z_G(t)=\sum_{k\ge 0}W_k(G)\,t^k/k!$, a formal power series with $Z_G(0)=1$,
- $\kappa_k(G)=k!\,[t^k]\log Z_G(t)$ (formal logarithm), the cumulants,
- $T(G)$ = number of triangles of $G$, $\mathrm{Cat}_j=\binom{2j}{j}/(j+1)$.

For a set $Q$ of edges, $V(Q)$ is the set of endpoints, and $\operatorname{rk}Q=|V(Q)|-c(Q)$ where $c(Q)$ is the
number of connected components of the graph $(V(Q),Q)$. This is the number of edges of a spanning forest.

## 1. Results

**Theorem A.** For every $r\ge 1$ there are graphs $G_r,H_r$ on the same number $n_r$ of sites with
$M_{2j}(G_r)=M_{2j}(H_r)$ for $1\le j\le r$ and $T(G_r)\ne T(H_r)$. One can take $G_r$ to be $D_r\ge 1$ disjoint
triangles together with disjoint stars, and $H_r$ a disjoint union of stars (padded with isolated sites).

**Theorem B.** For every $r\ge 1$ there are connected graphs $G^*_r,H^*_r$ with the same number of sites and the same
number of edges, with $M_{2j}(G^*_r)=M_{2j}(H^*_r)$ for $1\le j\le r$ and $T(G^*_r)-T(H^*_r)=D'_r\ge 1$.

**Corollary C.** For no fixed $r$ do the moments $M_2,\dots,M_{2r}$ (together with $n$) determine the number of
triangles, even among connected graphs. This answers the second part of Question 4 of arXiv:2610.14373 in the
negative, in the only non-trivial reading, with $r$ independent of $n$. (For a fixed $n$ the spectrum has at most
$n!$ distinct eigenvalues, so finitely many moments determine it, and some $r(n)$ always works.)

*Proof of C.* This is Theorems A and B. $\square$

**Remark (not a finding of this work).** Let $r(n)$ be the smallest $r$ such that $M_2,\dots,M_{2r}$ separate all
graphs on $n$ sites (source paper, section 9.4, item 2). A counting argument, pointed out in review, shows that
$r(n)$ is unbounded and in fact grows almost linearly. For $n\ge2$ a graph on $n$ sites has
$m\le\binom n2<n^2$ edges, so $0\le W_{2j}\le m^{2j}<n^{4j}$, and the vector $(W_2,\dots,W_{2r})$ takes at most
$\prod_{j=1}^r n^{4j}=n^{2r(r+1)}$ values. There are at least $2^{\binom n2}/n!\ge 2^{\binom n2}/n^n$ isomorphism
classes of graphs on $n$ sites. If $M_2,\dots,M_{2r}$ separate them, then
$2r(r+1)\log_2n\ge\binom n2-n\log_2n$, hence $r(n)\ge\sqrt{\big(\binom n2-n\log_2n\big)/(2\log_2n)}-1
=(1-o(1))\,n/(2\sqrt{\log_2n})$. Theorem A only gives the much weaker $r(n)>r$ for $n\ge n_r$ (padding with
isolated sites keeps all $W_k$). The point of Theorems A and B is the triangle count, which counting cannot reach,
since counting does not say which invariant the colliding graphs differ in.

**Explicit pairs.** `pairs.json` lists pairs for Theorem A with $r=1,\dots,8$ (sizes $n_r$ = 6, 18, 15, 133, 4210,
1563820, 1745712308, 24172835409148), connected pairs for Theorem B with $r=1,2,3$ on 8, 51 and 167 sites, and
smaller disconnected pairs found by a lattice-reduction search (best found in a search, not optimal) for
$r=4,\dots,8$ on 15, 23, 45, 91 and 143 sites. Section 6 describes how each is checked.

## 2. Words, disjoint unions, cumulants

**Lemma 1.** $M_k(G)=n!\,W_k(G)$, and $W_k(G)=0$ for odd $k$.

*Proof.* $A_G^k=\sum_{(e_1,\dots,e_k)\in E^k}\tau_{e_1}\cdots\tau_{e_k}$ in the group algebra. In the regular
representation the trace of $\sigma\in S_n$ is $n!$ if $\sigma=\mathrm{id}$ and $0$ otherwise. A product of an odd
number of transpositions is an odd permutation, so it is not the identity. $\square$

So $W_k(G)$ depends only on the edge set $E$, not on $n$. Adding isolated sites does not change $W_k$.

**Lemma 2 (disjoint unions).** Let $E=E_1\sqcup E_2$ where no edge of $E_1$ shares an endpoint with an edge of
$E_2$. Then $W_k(E)=\sum_{j=0}^k\binom{k}{j}W_j(E_1)W_{k-j}(E_2)$, that is $Z_E=Z_{E_1}Z_{E_2}$, and
$\kappa_k(E)=\kappa_k(E_1)+\kappa_k(E_2)$ for all $k$.

*Proof.* A word in $E$ of length $k$ is obtained in exactly one way by choosing the set of $j$ positions that carry
letters of $E_1$, a word $u$ of length $j$ in $E_1$ and a word $v$ of length $k-j$ in $E_2$. Transpositions with
disjoint supports commute, so the product of the word equals $\pi_u\pi_v$ with $\pi_u\in\mathrm{Sym}(V(E_1))$ and
$\pi_v\in\mathrm{Sym}(V(E_2))$. These two subgroups intersect only in the identity and commute, so
$\pi_u\pi_v=\mathrm{id}$ if and only if $\pi_u=\pi_v=\mathrm{id}$. Counting gives the formula, which is the
coefficient form of $Z_E=Z_{E_1}Z_{E_2}$. Taking formal logarithms gives additivity. $\square$

(The source paper proves the same shuffle identity for words that use every edge, Proposition 2.)

**Moments and cumulants.** From $\log Z=\sum_k\kappa_kt^k/k!$ one gets $W_m=\sum_{j=1}^{m}\binom{m-1}{j-1}\kappa_j
W_{m-j}$ for $m\ge 1$. This system is triangular with unit diagonal, so for each $N$ the vectors
$(W_1,\dots,W_N)$ and $(\kappa_1,\dots,\kappa_N)$ determine each other. All odd $W_k$ vanish, hence all odd
$\kappa_k$ vanish. Consequently, for two graphs on the same number of sites:

(2.1) $M_{2j}(G)=M_{2j}(H)$ for $1\le j\le r$ $\iff$ $\kappa_{2j}(G)=\kappa_{2j}(H)$ for $1\le j\le r$.

**Weighted homogeneity.** Expanding $\log(1+u)=\sum_{l\ge1}(-1)^{l-1}u^l/l$ with $u=\sum_{a\ge1}W_at^a/a!$ shows
$\kappa_{2j}=\Phi_j(W_1,\dots,W_{2j})$, where $\Phi_j$ is a polynomial with rational coefficients, not depending on
the graph, each of whose monomials $W_{a_1}\cdots W_{a_l}$ has $a_1+\dots+a_l=2j$, $a_i\ge 1$.

## 3. Locality of cumulants

**Lemma 3 (rank bound).** If a word of length $a$ has product $\mathrm{id}$ and uses exactly the edge set $R$, then
$a\ge 2\operatorname{rk}R$.

*Proof.* For a permutation $\sigma$ of $[n]$ let $c(\sigma)$ be its number of cycles. For a transposition $(x\,y)$,
the permutation $\sigma'=\sigma(x\,y)$ satisfies $\sigma'(x)=\sigma(y)$, $\sigma'(y)=\sigma(x)$ and
$\sigma'(z)=\sigma(z)$ otherwise. If $x,y$ lie in one cycle $(x\ \sigma(x)\ \dots\ y\ \sigma(y)\ \dots)$ of
$\sigma$, this cycle splits into $(x\ \sigma(y)\ \dots)$ and $(y\ \sigma(x)\ \dots)$, so $c$ grows by one. If they
lie in different cycles, the two cycles merge and $c$ drops by one. All other cycles are unchanged.
Let the word be $e_1\dots e_a$, $\sigma_i=\tau_{e_1}\cdots\tau_{e_i}$, and let $F_i$ be the graph with edges
$e_1,\dots,e_i$. Each cycle of $\sigma_i$ lies inside one component of $F_i$, because $\sigma_i$ is a product of
transpositions inside components. Call step $i$ new if $e_i$ joins two different components of $F_{i-1}$. Exactly
$\operatorname{rk}R$ steps are new (Kruskal). At a new step the endpoints of $e_i$ lie in different cycles of
$\sigma_{i-1}$, so $c$ drops by one. Since $c(\sigma_0)=c(\sigma_a)=n$ and every step changes $c$ by $\pm1$, at
least $\operatorname{rk}R$ other steps raise $c$. So $a\ge 2\operatorname{rk}R$. $\square$

**Lemma 4 (locality).** For every $j\ge1$ there is a function $g_{2j}$ on finite edge sets, with rational values,
invariant under relabelling of sites, such that

(3.1) $\kappa_{2j}(X)=\sum_{\emptyset\ne Q\subseteq E(X)}g_{2j}(Q)$ for every graph $X$,

and $g_{2j}(Q)=0$ unless $Q$ is connected and $|V(Q)|\le j+1$.

*Proof.* For an edge set $R$ and $a\ge1$ let $w_a(R)$ be the number of words of length $a$ with product
$\mathrm{id}$ that use exactly the edges of $R$. It depends only on $R$ (up to relabelling), $w_a(\emptyset)=0$,
and $w_a(R)=0$ when $\operatorname{rk}R>a/2$ by Lemma 3. For any edge set $S$, $W_a(S)=\sum_{R\subseteq S}w_a(R)$
for $a\ge 1$. Hence a monomial of $\Phi_j$ evaluated at $S$ is
$W_{a_1}(S)\cdots W_{a_l}(S)=\sum_{R_1,\dots,R_l\subseteq S}\prod_i w_{a_i}(R_i)$. Group the terms by
$Q=R_1\cup\dots\cup R_l$. A non-zero term has $\operatorname{rk}R_i\le a_i/2$ and $R_i\ne\emptyset$. The union of
spanning forests of the $R_i$ spans $Q$, so $\operatorname{rk}Q\le\sum_i\operatorname{rk}R_i\le j$. Define
$g_{2j}(Q)$ as the sum over all monomials of $\Phi_j$ (with their coefficients) and all tuples with union $Q$. This
does not depend on $S$, it is invariant under relabelling, it vanishes for $Q=\emptyset$ and for
$\operatorname{rk}Q>j$, and $\kappa_{2j}(S)=\sum_{Q\subseteq S}g_{2j}(Q)$ for every edge set $S$. This is (3.1).

Möbius inversion on the Boolean lattice gives $g_{2j}(Q)=\sum_{S\subseteq Q}(-1)^{|Q\setminus S|}\kappa_{2j}(S)$.
Suppose $Q=Q_1\sqcup Q_2$ with $Q_1,Q_2$ non-empty and vertex-disjoint. Every $S\subseteq Q$ is $S_1\sqcup S_2$
with $S_i\subseteq Q_i$, and Lemma 2 gives $\kappa_{2j}(S)=\kappa_{2j}(S_1)+\kappa_{2j}(S_2)$. Then
$g_{2j}(Q)=\big(\sum_{S_2\subseteq Q_2}(-1)^{|Q_2\setminus S_2|}\big)\sum_{S_1}(-1)^{|Q_1\setminus S_1|}\kappa_{2j}(S_1)
+\big(\sum_{S_1\subseteq Q_1}(-1)^{|Q_1\setminus S_1|}\big)\sum_{S_2}(-1)^{|Q_2\setminus S_2|}\kappa_{2j}(S_2)=0$,
because $\sum_{S\subseteq P}(-1)^{|P\setminus S|}=0$ for a non-empty set $P$. So $g_{2j}(Q)=0$ for disconnected $Q$.
For connected $Q$, $\operatorname{rk}Q=|V(Q)|-1$, so $g_{2j}(Q)\ne0$ forces $|V(Q)|\le j+1$. $\square$

## 4. Stars and the semicircle law

Let $K_{1,s}$ be the star with centre $0$ and leaves $1,\dots,s$. A word in its edges is a word in the letters
$1,\dots,s$, the letter $x$ standing for $(0\,x)$. The pairing of a word in which every letter occurs exactly twice
matches the two positions of each letter. A pairing is non-crossing if there are no pairs $p<q$ and $p'<q'$ with
$p<p'<q<q'$.

**Lemma 5 (star words).** (i) In a word with product $\mathrm{id}$, every letter that occurs, occurs at least twice.
(ii) A word in $j$ distinct letters, each occurring exactly twice, has product $\mathrm{id}$ if and only if its
pairing is non-crossing.

*Proof.* (i) Suppose $x$ occurs once: the product is $\pi_u(0\,x)\pi_v$ with $u,v$ free of $x$. Then $\pi_v(x)=x$,
$(0\,x)$ sends $x$ to $0$, and $\pi_u(0)\ne x$ because $\pi_u(x)=x$, $\pi_u$ is injective and $0\ne x$. So the
product moves $x$.

(ii) "If": a non-crossing pairing of $2j\ge2$ positions has a pair of adjacent positions. (Take a pair $\{p,q\}$
with $q-p$ minimal. If $q>p+1$, the partner $q'$ of $p+1$ satisfies $p<q'<q$ since the pairing is non-crossing, and
then $|q'-(p+1)|<q-p$, a contradiction.) An adjacent pair $xx$ gives $(0\,x)(0\,x)=\mathrm{id}$. Deleting it
leaves a non-crossing pairing of the other letters, and induction on $j$ finishes.

"Only if", by induction on $j$ (the case $j=0$ is empty). Let the word be $x_1\dots x_{2j}$ with product
$\mathrm{id}$ and $\sigma_i=(0\,x_1)\cdots(0\,x_i)$. Use the cycle count $c$ of Lemma 3. At the first occurrence of a
letter $x$ at position $i$, no earlier transposition moves $x$, so $x$ is a fixed point of $\sigma_{i-1}$ and lies
in a different cycle from $0$: $c$ drops. There are $j$ first occurrences. As $c(\sigma_0)=c(\sigma_{2j})$, all $j$
second occurrences raise $c$. So at every second occurrence of $x$, the points $x$ and $0$ lie in the same cycle.
Let $q$ be the first position that is a second occurrence, of the letter $x=x_q$, first seen at $p<q$. Positions
$1,\dots,q-1$ carry distinct letters $y_1,\dots,y_{q-1}$ (with $y_p=x$). By induction on $k$,
$(0\,y_1)\cdots(0\,y_k)$ is the cycle $0\mapsto y_k\mapsto y_{k-1}\mapsto\dots\mapsto y_1\mapsto0$ (right
multiplication by $(0\,y_{k+1})$ sends $0\mapsto y_{k+1}\mapsto y_k$ and changes nothing else). Then
$\sigma_q=\sigma_{q-1}(0\,y_p)$ has the cycles $(0\ y_{p-1}\ \dots\ y_1)$ and $(y_p\ y_{q-1}\ y_{q-2}\ \dots\ y_{p+1})$.
Suppose $q>p+1$. The cycle $C=\{y_p,y_{p+1},\dots,y_{q-1}\}$ does not contain $0$, and the letters
$y_{p+1},\dots,y_{q-1}$ still have their second occurrence ahead, while $y_p$ is finished. Right multiplication by
$(0\,z)$ changes only the cycles through $0$ and $z$. A later first occurrence uses a letter $z$ that is a fixed
point, so $z\notin C$, and $C$ is unchanged. Let $q'>q$ be the first later position whose letter lies in $C$. It is a
second occurrence of some $y_i\in C$, and at that moment $y_i$ lies in the cycle $C$, which does not contain $0$.
Then $c$ drops at $q'$, a contradiction. Hence $q=p+1$: the letter $x$ occupies two adjacent positions. Delete
them. The remaining word has $j-1$ letters, each twice, and product $\mathrm{id}$, so its pairing is non-crossing
by induction. Re-inserting an adjacent pair cannot create a crossing. $\square$

**Lemma 6 (star moments and cumulants).** For $j\ge 1$:
(a) $W_{2j}(K_{1,s})=\sum_{\ell=1}^{j}\binom{s}{\ell}a_{j,\ell}$ with integers $a_{j,\ell}$ independent of $s$ and
$a_{j,j}=j!\,\mathrm{Cat}_j$. So $W_{2j}(K_{1,s})$ is a polynomial in $s$ of degree at most $j$ whose coefficient
of $s^j$ is $\mathrm{Cat}_j$.
(b) $\kappa_{2j}(K_{1,s})$ is a polynomial in $s$ of degree at most $j$, vanishing at $s=0$, whose coefficient of
$s^j$ is $c_{2j}:=(2j)!\,[t^{2j}]\log f(t)$ with $f(t)=\sum_{i\ge0}\mathrm{Cat}_i\,t^{2i}/(2i)!$.
($c_{2j}$ is the $2j$-th classical cumulant of the standard semicircle law.)

*Proof.* (a) Let $a_{j,\ell}$ be the number of words of length $2j$ in the letters $1,\dots,\ell$ that use every
letter and have product $\mathrm{id}$. Relabelling leaves is conjugation by a permutation fixing $0$, so it
preserves the property "product $\mathrm{id}$", and grouping words by their set of letters gives the sum. By
Lemma 5(i), $a_{j,\ell}=0$ for $\ell>j$. For $\ell=j$ every letter occurs exactly twice, and by Lemma 5(ii) the
words with product $\mathrm{id}$ are obtained by choosing a non-crossing pairing of the $2j$ positions
($\mathrm{Cat}_j$ choices, the standard count: the partner of position $1$ is some position $2i$, and the inside and
outside are independent non-crossing pairings, which gives the Catalan recursion) and assigning the $j$ letters to
the pairs ($j!$ ways). Since $\binom{s}{j}j!=s^j+O(s^{j-1})$, the coefficient of $s^j$ is $\mathrm{Cat}_j$.
(b) $\kappa_{2j}=\Phi_j(W_1,\dots,W_{2j})$. Odd $W$ vanish, so only monomials $W_{2b_1}\cdots W_{2b_l}$ with
$b_1+\dots+b_l=j$ contribute. Each $W_{2b}(K_{1,s})$ is a polynomial of degree at most $b$ with top coefficient
$\mathrm{Cat}_b$, so $\kappa_{2j}(K_{1,s})$ is a polynomial of degree at most $j$ with $s^j$ coefficient
$\Phi_j(m_1,\dots,m_{2j})$, where $m_{2b}=\mathrm{Cat}_b$ and $m_{\rm odd}=0$. By the definition of $\Phi_j$ this
equals $(2j)!\,[t^{2j}]\log f(t)=c_{2j}$. For $s=0$ the graph has no edges, $Z=1$, and all cumulants vanish. $\square$

**Lemma 7.** $(-1)^{j-1}c_{2j}>0$ for every $j\ge1$. In particular $c_{2j}\ne0$.

*Proof.* Since $\mathrm{Cat}_i/(2i)!=1/(i!(i+1)!)$, $f(t)=\sum_i t^{2i}/(i!(i+1)!)$. The Bessel function
$J_1(z)=\sum_i(-1)^i(z/2)^{2i+1}/(i!(i+1)!)$ satisfies $J_1(2\mathrm{i}t)/(\mathrm{i}t)=f(t)$, because
$(\mathrm{i}t)^{2i}=(-1)^it^{2i}$. By DLMF 10.21.15 (with $\nu=1$),
$J_1(z)=(z/2)\prod_{k\ge1}(1-z^2/j_k^2)$ for all complex $z$, where $0<j_1<j_2<\dots$ are the positive zeros of
$J_1$. Hence $f(t)=\prod_{k\ge1}(1+4t^2/j_k^2)$. At $t=1/2$ this is a convergent product of factors
$1+1/j_k^2>1$, so $\sum_k j_k^{-2}<\infty$. For real $|t|<j_1/2$ all $4t^2/j_k^2<1$, and
$\log f(t)=\sum_k\log(1+4t^2/j_k^2)=\sum_k\sum_{n\ge1}(-1)^{n-1}(4t^2/j_k^2)^n/n$.
The double series converges absolutely, since $\sum_k\sum_n(4t^2/j_k^2)^n/n=-\sum_k\log(1-4t^2/j_k^2)$ and
$-\log(1-x)\le x/(1-x)$ with $\sum_k j_k^{-2}<\infty$. Exchanging the sums,
$\log f(t)=\sum_{n\ge1}(-1)^{n-1}\frac{4^n\sigma_n}{n}t^{2n}$ with $\sigma_n=\sum_kj_k^{-2n}>0$ (the Rayleigh sums,
DLMF 10.21.55). The function $\log f$ is analytic near $0$ and its Taylor series is the formal logarithm of the power
series $f$. Comparing coefficients, $c_{2n}=(2n)!\,(-1)^{n-1}4^n\sigma_n/n$, which is non-zero with sign
$(-1)^{n-1}$. $\square$

(Values: $c_2,c_4,c_6,c_8,c_{10}=1,-1,5,-56,1092$. `verify.py` checks the signs exactly for $j\le60$.)

**Lemma 7 is known.** Josuat-Vergès (arXiv:1203.3157, section 5, equation (11)) writes
$-\log\big(\sum_n(-1)^n\mathrm{Cat}_nz^{2n}/(2n)!\big)=\sum_n\tilde k_{2n}(0)z^{2n}/(2n)!$. Putting $z=\mathrm{i}t$
gives $c_{2n}=(-1)^{n-1}\tilde k_{2n}(0)$. That paper lists $\tilde k_{2n}(0)=1,1,5,56,\dots$, proves that
$\tilde k_{2n}(q)$ has non-negative coefficients (Theorem 3.4), credits the positivity of the integers
$\tilde k_{2n}(0)$ to Lassalle (Lassalle's paper was not opened here), and notes the link with $\log(J_1(2z)/z)$
(after its Theorem 5.7). The proof above is included only to keep the argument self-contained.

**Lemma 6(a) is classical in leading order.** That star generators under the canonical trace of the group algebra
have a semicircle limit law goes back to Biane (1995), as described in arXiv:2203.01763 (Campbell, Köstler, Nica),
introduction. Biane's paper was not opened here. Lemma 6 gives the exact form needed below (a polynomial in $s$
with leading coefficient $\mathrm{Cat}_j$), with a self-contained proof.

## 5. Proof of Theorem A

Fix $r$. Let $v_s=(\kappa_2(K_{1,s}),\dots,\kappa_{2r}(K_{1,s}))\in\mathbb{Q}^r$ for $s=1,\dots,r$, and let $V$ be the
$r\times r$ matrix with rows $v_s$. By Lemma 6(b), $\kappa_{2j}(K_{1,s})=\sum_{i=1}^{j}b_{ij}s^i$ with $b_{jj}=c_{2j}$.
So $V=SB$ with $S_{s,i}=s^i$ ($1\le s,i\le r$) and $B$ upper triangular with diagonal $c_2,\dots,c_{2r}$. We have
$\det S=r!\prod_{1\le a<b\le r}(b-a)\ne0$ (take the factor $s$ out of row $s$ and use Vandermonde), and
$\det B=\prod_j c_{2j}\ne0$ by Lemma 7. So $v_1,\dots,v_r$ is a basis of $\mathbb{Q}^r$.

Write $u=(\kappa_2(K_3),\dots,\kappa_{2r}(K_3))=\sum_s\lambda_sv_s$ with $\lambda_s\in\mathbb{Q}$. Let $D\ge1$ be the
least common denominator of the $\lambda_s$, $\alpha_s=\max(0,-D\lambda_s)$ and $\beta_s=\max(0,D\lambda_s)$,
integers. Then $Du+\sum_s\alpha_sv_s=\sum_s\beta_sv_s$. Let $G_r$ be the disjoint union of $D$ triangles and
$\alpha_s$ copies of $K_{1,s}$ ($s=1,\dots,r$), and $H_r$ the disjoint union of $\beta_s$ copies of $K_{1,s}$. Place
both on $n_r=\max(|V(G_r)|,|V(H_r)|)$ sites, filling with isolated sites. By Lemma 2,
$\kappa_{2j}(G_r)=D\kappa_{2j}(K_3)+\sum_s\alpha_s\kappa_{2j}(K_{1,s})=\sum_s\beta_s\kappa_{2j}(K_{1,s})=\kappa_{2j}(H_r)$
for $j\le r$. By (2.1), $M_{2j}(G_r)=M_{2j}(H_r)$ for $j\le r$. Stars have no triangles, so $T(G_r)=D\ge1$ and
$T(H_r)=0$. $\square$

## 6. Proof of Theorem B

Fix $r\ge1$ and put $L=r$. For a connected graph $C$ with a chosen root $v\in V(C)$, the tailed graph $C^+$ is $C$
with a new path $v=p_0,p_1,\dots,p_L$ attached ($L$ new sites and $L$ new edges). The head of $C^+$ is $V(C)$, and
$p_L$ is its tail end. We use the pieces $K_3^+$ (root any vertex), $C_4^+$ (root any vertex), and $X_s=K_{1,s}^+$
rooted at the centre, for $s=0,\dots,r$ ($X_0$ is a path with $L$ edges).

**Lemma 8.** For $1\le j\le r$, $q_j(s):=\kappa_{2j}(X_s)$ is a polynomial in $s$ of degree exactly $j$ with leading
coefficient $c_{2j}$.

*Proof.* Apply (3.1) to $X_s$. A connected non-empty $Q\subseteq E(X_s)$ either avoids the centre $0$, and then
lies in the path $p_1\dots p_L$ (its contribution does not depend on $s$), or contains $0$, and then consists of the
star edges to a set of $\ell$ leaves and the first $\lambda$ tail edges ($0\le\lambda\le L$, $\ell+\lambda\ge1$).
Such a $Q$ is isomorphic to a spider $S(\ell,\lambda)$ that depends only on $(\ell,\lambda)$, and there are
$\binom{s}{\ell}$ of them for each $(\ell,\lambda)$. Only $\ell+\lambda\le j$ contributes. So
$q_j(s)=\mathrm{const}+\sum_{\ell,\lambda}\binom{s}{\ell}g_{2j}(S(\ell,\lambda))$, a polynomial of degree at most
$j$ whose $s^j$ coefficient comes only from $(\ell,\lambda)=(j,0)$ and equals $g_{2j}(K_{1,j})/j!$. The same
classification for the plain star gives $\kappa_{2j}(K_{1,s})=\sum_{\ell=1}^{j}\binom{s}{\ell}g_{2j}(K_{1,\ell})$, whose
$s^j$ coefficient is also $g_{2j}(K_{1,j})/j!$, and this equals $c_{2j}$ by Lemma 6(b). It is non-zero by Lemma 7.
$\square$

**Linear system.** Let $N$ be the $(r+1)\times(r+1)$ matrix with rows indexed by $j=0,\dots,r$ and columns by
$s=0,\dots,r$, with $N_{0,s}=1$ and $N_{j,s}=q_j(s)$. The polynomials $1,q_1,\dots,q_r$ have degrees $0,1,\dots,r$, so
$N=B'S'$ with $S'_{i,s}=s^i$ ($0\le i,s\le r$, a Vandermonde matrix on the distinct nodes $0,\dots,r$) and $B'$
triangular with diagonal $1,c_2,\dots,c_{2r}$. So $N$ is invertible. Let $\lambda$ solve $N\lambda=b$ with $b_0=0$
and $b_j=\kappa_{2j}(K_3^+)-\kappa_{2j}(C_4^+)$. Let $D'\ge1$ be the common denominator,
$\alpha_s=\max(0,-D'\lambda_s)$, $\beta_s=\max(0,D'\lambda_s)$. Row $0$ gives $\sum_s\alpha_s=\sum_s\beta_s=:N_0$.
Let $\mathcal G$ be the list of pieces with $D'$ copies of $K_3^+$ and $\alpha_s$ copies of $X_s$, and $\mathcal H$
the list with $D'$ copies of $C_4^+$ and $\beta_s$ copies of $X_s$. Both lists have $N_1=D'+N_0$ pieces, and

(6.1) $\sum_{P\in\mathcal G}\kappa_{2j}(P)=\sum_{P\in\mathcal H}\kappa_{2j}(P)$ for $1\le j\le r$.

**Gluing.** $G^*$ is the disjoint union of the pieces of $\mathcal G$ plus one new site $z$ joined to the tail end of
every piece. $H^*$ is built from $\mathcal H$ in the same way. Let $Y$ be the graph formed by $z$ and the sites
$p_1,\dots,p_L$ of all $N_1$ tails, with the edges $p_ip_{i+1}$ ($1\le i<L$) and $p_Lz$. Let $\Pi$ be a path on $L$
sites. Both depend only on $N_1$ and $L$.

**Lemma 9.** For $1\le j\le L$: $\kappa_{2j}(G^*)=\kappa_{2j}(Y)+\sum_{P\in\mathcal G}\big(\kappa_{2j}(P)-\kappa_{2j}(\Pi)\big)$,
and the same holds for $H^*$ with $\mathcal H$.

*Proof.* By (3.1), $\kappa_{2j}(G^*)$ is the sum of $g_{2j}(Q)$ over connected non-empty $Q\subseteq E(G^*)$ with
$|V(Q)|\le j+1$. If $V(Q)$ meets the head of a piece $P$, then $Q$ avoids $z$. Indeed any path from a head site to
$z$ runs through $p_0,p_1,\dots,p_L,z$, which are $L+2\ge j+2$ sites. Since the only edges leaving $P$ go to $z$
and $Q$ is connected, $Q\subseteq E(P)$. If $V(Q)$ meets no head, then $Q\subseteq E(Y)$. So
$\kappa_{2j}(G^*)=\sum_P\sum_{Q\subseteq E(P),\,V(Q)\cap\mathrm{head}\ne\emptyset}g_{2j}(Q)+\sum_{Q\subseteq E(Y)}g_{2j}(Q)$.
The last sum is $\kappa_{2j}(Y)$ by (3.1). For a piece $P$, the sets $Q\subseteq E(P)$ that miss the head are
exactly the subsets of the edges among $p_1,\dots,p_L$ (the edge $p_0p_1$ meets the head), whose total is
$\kappa_{2j}(\Pi)$. And all $Q\subseteq E(P)$ together give $\kappa_{2j}(P)$. $\square$

*Proof of Theorem B.* By Lemma 9 and (6.1), and since both lists have $N_1$ pieces,
$\kappa_{2j}(G^*)=\kappa_{2j}(H^*)$ for $1\le j\le r$. Both graphs are connected (each piece is connected and
attached to $z$). Their edge numbers are $\kappa_2$, hence equal. A tree piece has one more site than edges,
$K_3^+$ and $C_4^+$ have as many sites as edges, and both lists contain $N_0$ tree pieces, so the site numbers
$1+\sum_P|V(P)|=1+\sum_P|E(P)|+N_0$ agree. By (2.1), $M_{2j}(G^*)=M_{2j}(H^*)$ for $j\le r$. The neighbours of $z$
are tail ends of different pieces and are pairwise non-adjacent, so no triangle contains $z$. Each $K_3^+$ has one
triangle and the other pieces have none. Thus $T(G^*)=D'$ and $T(H^*)=0$. $\square$

## 7. Explicit pairs and how they are checked

- Theorem A pairs, $r=1,\dots,8$: `verify.py` (Claim 3) recomputes $\lambda$ from star cumulants (exact
  Jucys-Murphy content formula, itself checked against brute force for every star used, $s\le8$, through order
  18), rebuilds $W_0,\dots,W_{2r+2}$ of
  both sides by the product rule of Lemma 2, and checks equality up to $W_{2r}$ and inequality at $W_{2r+2}$. For
  $r\le2$ it also counts words directly on the whole union. Example $r=3$: $G$ = $K_3$ plus two copies of $K_{1,3}$
  (11 sites), $H$ = three copies of $K_2$ plus three copies of $K_{1,2}$ (15 sites), padded to 15 sites. Both have
  $(W_2,W_4,W_6)$ equal and $W_8=363519$ versus $366879$.
- Theorem B pairs, $r=1,2,3$ (8, 51 and 167 sites): Claim 4 rebuilds them and counts words directly on the whole
  connected graphs, by $W_{2j}=\sum_\sigma c_j(\sigma)^2$ where $A^j=\sum_\sigma c_j(\sigma)\sigma$. This check does not
  use Lemma 4 or Lemma 9. For $r=3$: $(W_2,W_4,W_6)=(171,86197,71255813)$ for both, $T=5$ versus $0$. The
  construction for $r=4$ gives 379065 sites (not checked directly).
- Lattice-reduction pairs, $r=4,\dots,8$ (Claim 5): disjoint unions of connected graphs on at most 7 sites.
  Component moments are computed by brute force in the regular representation of $S_7$ or smaller, then combined by
  Lemma 2. They were found with `src/smallpairs.py` (LLL over the cumulant vectors of the 143 connected cographs on
  2 to 7 sites). The sizes 15, 23, 45, 91, 143 are best found in that search, not optimal.

## 8. What stays open, and evidence on it

The first part of Question 4 (does the full spectrum determine $T$?) stays open. Theorems A and B show that a
positive answer must use moments of unbounded order. Search evidence, not claimed as a theorem:

- All cographs on at most 13 sites (137908 on 13 sites) have pairwise distinct spectra. The spectra are exact per
  irreducible representation: disjoint union by Littlewood-Richardson coefficients, complement by
  $A_{\bar G}=C-A_G$ with $C$ the central sum of all transpositions (`src/cographs.py`, `runs/cographs_13.log`).
- For the 404 connected cographs on 2 to 8 sites, $|V|!\,x^m Z_F$ (with $x=e^t$) factors over $\mathbb{Q}$ as a power
  of $x^2+1$ times one irreducible polynomial, and these irreducible parts are pairwise distinct
  (`src/factor_z.py`, `runs/factor_z8.log`). So no two different multisets of such components give cospectral
  disjoint unions.

## 9. Closest earlier results

- arXiv:2610.14373, Proposition 7(c): one connected pair on 9 sites with equal $M_2,\dots,M_8$ and $T=4,3$ (the case
  $r=4$). Theorems A and B give such pairs for every $r$, connected ones included, so the "more modestly" part of
  Question 4 has a negative answer.
- arXiv:2610.14373, Proposition 2 and Theorem 2: the shuffle identity and the rank bound for words. Lemma 2 and
  Lemma 3 are the same arguments.
- Known ingredients used here: the non-vanishing and alternating sign of the classical cumulants of the semicircle
  law (Lemma 7) is known (arXiv:1203.3157, section 5, crediting Lassalle). The semicircle limit of star generators
  behind the leading term in Lemma 6 goes back to Biane (as described in arXiv:2203.01763). Proofs are included only
  for self-containment.
- New here: the use of cumulants of $\operatorname{tr}e^{tA_G}/n!$ (additivity and the locality Lemma 4), the exact
  polynomial form of star cumulants (Lemma 6), the elimination of the triangle vector (Theorem A) and the
  tail-and-glue construction for connected pairs (Lemmas 8, 9, Theorem B).
- The unboundedness of $r(n)$ is not claimed as a finding. It follows from the counting argument in the Remark of
  section 1. Neither counting nor the Weisfeiler-Leman route gives Theorem A or B. Counting does not control which
  invariant differs, and graphs that Weisfeiler-Leman cannot separate have equal triangle counts.
