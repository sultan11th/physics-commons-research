# The meandric crossing keeps a positive correlation with the endpoint height difference

## 0. Statement

Let $`m=2n-1`$ and let $`U,V`$ be independent simple symmetric walks from zero with $`m`$ steps. The graph, the marks, the event $`A`$, and
$`f=\mathbf 1_A-\tfrac12`$, $`S=(V_m-U_m)/\sqrt m`$, $`a_n=\mathbb E[fS]`$ are those of the problem.

**Theorem.** For every $`n\ge 2`$

```math
a_n\ \ge\ 9\cdot10^{-6}\Big(1-\frac1{n^2}\Big),\qquad\text{and } a_1=\tfrac12 .
```

Hence $`a_n\ge 6\cdot10^{-6}`$ for every $`n\ge1`$ and $`\liminf a_n\ge 9\cdot10^{-6}\gt 0`$. The answer to the question is yes.

**Corollary.** Take the stationary chain of the problem and $`c_n(t)=\mathbb E[U_m(0)U_m(t)]/m`$. Let $`t=t(n)\ge 1`$ be any sequence of integer times,
even or odd, with $`c_n(t(n))\to1`$. Then

```math
\liminf_{n\to\infty}\Pr(A_0\cap A_{t(n)})\ \ge\ \tfrac14+\tfrac12\big(\liminf_{n\to\infty} a_n\big)^2\ \gt \ \tfrac14 .
```

So for this chain no time sequence has both limits of Wei's Conjecture 3.

The chain in Section 4 of Wei's paper (arXiv:2610.03730) is worded differently. It acts on walks with $`2n`$ steps, one more than the box has, and it has no idle move. So the corollary does not apply to it word for word. Section 6.1 proves
the same conclusion for that chain as printed, with $`A`$ the crossing event of the problem:

**Corollary 2.** For the chain printed in Section 4 of arXiv:2610.03730, every sequence $`t(n)`$ with $`c_n(t(n))\to1`$ satisfies $`\liminf\Pr(A\cap A^{t(n)})\ge\tfrac14+\tfrac12(\liminf a_n)^2\gt \tfrac14`$.

The theorem uses no unproved assumption and no numerical step other than the evaluation of two explicit constants (Section 5).
The corollaries use in addition one published theorem, the uniqueness of the infinite noodle.
The constant is not sharp. Simulations quoted in the discussion of the problem give $`a_n`$ near $`0.41`$ to $`0.43`$, which is more than $`4\cdot10^4`$ times larger.

## 1. Notation and the structure of one walk

Let $`W`$ be a walk on $`[0,\ell]`$ with $`W_0=0`$ and steps $`x_1,\dots,x_\ell\in\{\pm1\}`$. Here $`\ell\ge0`$ is arbitrary. Read $`+1`$ as an opening
and $`-1`$ as a closing parenthesis and match them as usual. Steps $`a\lt b`$ are matched iff $`x_a=1`$, $`x_b=-1`$ and $`W_{a-1}=W_b\lt W_k`$ for $`a\le k\lt b`$.
Hence **the edges $`\{i,k\}`$, $`i\lt k`$, that $`W`$ gives to the graph are exactly the matched pairs $`(i+1,k)`$.** The two ends of an edge have equal parity.

Let $`p`$ be the number of unmatched steps, $`L`$ the number of unmatched down steps and $`R=p-L`$. An unmatched up step cannot be followed by an
unmatched down step, so all unmatched downs precede all unmatched ups. Let $`s_1\lt \dots\lt s_p`$ be the unmatched steps, $`s_0=0`$, $`s_{p+1}=\ell+1`$.
For $`0\le k\le p`$ put $`e_k=s_{k+1}-1`$. The steps strictly between $`s_k`$ and $`s_{k+1}`$ form a balanced word. So $`W\ge W_{s_k}`$ on
$`[s_k,e_k]`$ and $`W_{e_k}=W_{s_k}`$. Define the *region*

```math
J_k=\{i\in[s_k,e_k]:\ W_i=W_{s_k}\},\qquad 0\le k\le p .
```

A vertex $`i`$ is a *left record* of $`W`$ if $`W_i\lt W_k`$ for all $`k\lt i`$, and a *right record* if $`W_i\lt W_k`$ for all $`k\gt i`$. Vertex $`0`$ is a left record and
vertex $`\ell`$ is a right record.

**Lemma 1.**
(a) Each $`J_k`$ lies in one component of the graph. All its vertices have the same parity. The parities of $`J_{k-1}`$ and $`J_k`$ differ.
(b) The left records are $`s_0,\dots,s_L`$. The right records are $`e_L,\dots,e_p`$.
(c) The matched pairs, $`p`$, the $`s_k`$ and the $`J_k`$ do not change if the signs of the unmatched steps are changed to any other pattern of the form
"first $`l`$ downs, then $`p-l`$ ups", $`0\le l\le p`$.

*Proof.* (a) Two consecutive elements $`i\lt i'`$ of $`J_k`$ have equal heights and larger heights between them, so they form an edge. The
vertices $`e_{k-1}=s_k-1\in J_{k-1}`$ and $`s_k\in J_k`$ are consecutive integers, so their parities differ.
(b) For $`k\le L`$ the walk has reached $`s_k`$ by unmatched downs and balanced words, so $`W_{s_k}=-k`$ is smaller than every earlier height. Let
$`i`$ be another vertex. If $`s_k\lt i\le e_k`$ for some $`k`$, then $`W_i\ge W_{s_k}`$, so $`i`$ is not a left record. If $`i=s_k`$ with $`k\gt L`$, then
step $`s_k`$ is up, so $`W_i\gt W_{i-1}`$. The second statement is the first one for the reversed walk.
(c) Between consecutive unmatched steps the words stay balanced, so all old pairs are still matched. The remaining word of downs followed by ups has no
matched pair. Everything listed is a function of the matched pairs. $`\square`$

For the pair $`(U,V)`$ let $`M`$ be the collection of all matched pairs of both walks, called the *structure*. Write $`p_U,L_U,R_U,J^U_k`$ and $`p_V,L_V,R_V,J^V_k`$.

**Lemma 2 (re-signing).** Given $`M`$, the variables $`L_U`$ and $`L_V`$ are independent, $`L_U`$ is uniform on $`\{0,\dots,p_U\}`$ and $`L_V`$ is uniform on
$`\{0,\dots,p_V\}`$.

*Proof.* By Lemma 1(c) the pairs of walks with structure $`M`$ are in bijection with the pairs $`(L_U,L_V)`$ in the product set. All pairs of walks have the same
probability. $`\square`$

## 2. Duality

Colour the vertices by parity, one parity green and the other red. Both choices are allowed here. Let
- $`A`$: some green component contains a left record of $`U`$ and a right record of $`V`$,
- $`A^*`$: some red component contains a right record of $`U`$ and a left record of $`V`$.

With even vertices green, $`A`$ is the event of the problem. By Lemma 1, $`A`$ holds iff a green component meets $`J^U_k`$ for some $`k\le L_U`$ and $`J^V_{k'}`$ for
some $`k'\ge L_V`$. Likewise $`A^*`$ holds iff a red component meets $`J^U_k`$ for some $`k\ge L_U`$ and $`J^V_{k'}`$ for some $`k'\le L_V`$.

**Lemma 3 (duality).** For every $`\ell\ge0`$, both colourings and every pair of walks, exactly one of $`A,A^*`$ holds.

For boxes with equally many vertices of both colours this is Proposition 2.1 of Borga, Gwynne and Park (arXiv:2212.00534). Here is a self-contained proof.

*Not both.* Draw each edge $`\{i,k\}`$ of $`U`$ as a semicircle over $`[i,k]`$ in the upper half plane, and each edge of $`V`$ as a semicircle in the lower half plane.
Two edges of the same walk $`W`$ with $`i\lt i'\lt k\lt k'`$ do not exist. Indeed $`i'\in(i,k)`$ gives $`W_{i'}\gt W_k`$, and $`k\in(i',k')`$ gives $`W_k\gt W_{i'}`$. So two semicircles
meet at most in a common endpoint, and then they have the same colour. Suppose $`A`$ holds through a green path from a left record $`i`$ of $`U`$ to a right
record $`i'`$ of $`V`$, and $`A^*`$ holds through a red path from a right record $`j`$ of $`U`$ to a left record $`j'`$ of $`V`$. The vertical ray upwards from $`i`$ meets no
semicircle of $`U`$ except at $`i`$. An edge $`\{a,b\}`$ with $`a\lt i\lt b`$ would give $`U_i\gt U_a`$. In the same way the ray upwards from $`j`$, and the rays downwards from
$`i'`$ and $`j'`$, meet no semicircle except at their start. We have $`i\ne j`$. If $`j\lt i`$, then $`U_i\lt U_j`$ because $`i`$ is a left record and $`U_j\lt U_i`$ because $`j`$ is a
right record, a contradiction. So $`i\lt j`$. The same argument for $`V`$ gives $`j'\lt i'`$. Hence in a strip $`\mathbb R\times[-H,H]`$ with $`H\gt \ell`$ there is a green curve from
$`(i,H)`$ to $`(i',-H)`$ and a red curve from $`(j,H)`$ to $`(j',-H)`$ with $`i\lt j`$ and $`i'\gt j'`$. By the Jordan curve theorem they meet. But they have no common point by the
above. Contradiction.

*At least one.* Suppose neither holds. Let $`G`$ be the set of green vertices whose component contains a left record of $`U`$, and $`Q`$ the set of red
vertices whose component contains a right record of $`U`$. For a step $`s`$ let $`g(s)`$ and $`r(s)`$ be the green and the red vertex of $`\{s-1,s\}`$. Let $`F`$ be the set of
steps with $`g(s)\in G`$ and $`r(s)\in Q`$.

If $`a\lt b`$ are matched in $`U`$ or in $`V`$, then $`\{a-1,b\}`$ is an edge. The vertices $`a`$ and $`b-1`$ have the same height and no lower height between them, so they are joined
by a chain of edges (or are equal). So $`g(a),g(b)`$ are in one component and $`r(a),r(b)`$ are in one component. Therefore $`F`$ is a union of matched pairs of $`U`$ and
unmatched steps of $`U`$, and the same is true for $`V`$. Consequently

```math
\#\{s\in F\text{ unmatched in }U\}\ \equiv\ |F|\ \equiv\ \#\{s\in F\text{ unmatched in }V\}\pmod 2. \tag{1}
```

*Count for $`V`$.* Let $`s`$ be the $`k`$-th unmatched step of $`V`$. It lies between $`J^V_{k-1}`$ and $`J^V_k`$. If $`k\le L_V`$, then $`r(s)`$ lies in a region of index at most
$`L_V`$, which contains a left record of $`V`$. If $`r(s)\in Q`$, then $`A^*`$ holds. So $`s\notin F`$. If $`k\gt L_V`$, then $`g(s)`$ lies in a region of index at least $`L_V`$, which
contains a right record of $`V`$. If $`g(s)\in G`$, then $`A`$ holds. So $`s\notin F`$. The right side of (1) is $`0`$.

*Count for $`U`$.* Write $`L=L_U`$, $`p=p_U`$, $`J_k=J^U_k`$. Green regions of index at most $`L`$ lie in $`G`$. Red regions of index at least $`L`$ lie in $`Q`$. Let $`s`$ be the $`k`$-th
unmatched step of $`U`$.

Let $`k\le L`$. Then $`g(s)\in G`$, so $`s\in F`$ iff the red one of $`J_{k-1},J_k`$ lies in $`Q`$. A red region $`J_i`$ with $`0\lt i\lt L`$ accounts for the two steps number $`i`$ and $`i+1`$ or for none.
If $`J_0`$ is red, then it contains vertex $`0`$, a left record of $`V`$, so $`J_0\not\subset Q`$ because $`A^*`$ fails. In particular $`L\ge1`$ in this case, since $`J_L\subset Q`$ if it is red. So
$`J_0`$ accounts for no step. If $`J_L`$ is red, then $`L\ge1`$, $`J_L\subset Q`$, and $`J_L`$ accounts for exactly one step with $`k\le L`$, namely $`k=L`$. So the number of $`s\in F`$ with $`k\le L`$ is
odd iff $`J_L`$ is red.

Let $`k\gt L`$. Then $`r(s)\in Q`$, so $`s\in F`$ iff the green one of $`J_{k-1},J_k`$ lies in $`G`$. A green $`J_i`$ with $`L\lt i\lt p`$ accounts for two steps or none. If $`J_p`$ is green, it contains vertex $`\ell`$, a right
record of $`V`$, so $`J_p\not\subset G`$ because $`A`$ fails. In particular $`p\gt L`$ in this case, and $`J_p`$ accounts for no step. If $`J_L`$ is green, then $`p\gt L`$, $`J_L\subset G`$, and it accounts for exactly one step with
$`k\gt L`$, namely $`k=L+1`$. So the number of $`s\in F`$ with $`k\gt L`$ is odd iff $`J_L`$ is green.

$`J_L`$ is either red or green, so the left side of (1) is odd. Contradiction. $`\square`$

**Lemma 4 (symmetry).** If $`\ell`$ is odd, then $`\Pr(A\mid p_U,p_V)=\Pr(A^*\mid p_U,p_V)=\tfrac12`$.

*Proof.* Replace both walks by their reversals $`W'_i=W_{\ell-i}-W_\ell`$. This preserves the law, mirrors the edges, keeps $`p_U`$ and $`p_V`$, exchanges left and right records, and for odd $`\ell`$ it
exchanges the two colours. So it exchanges $`A`$ and $`A^*`$. Lemma 3 gives the claim. $`\square`$

## 3. The covariance given the structure

Fix $`M`$. By the description before Lemma 3, $`\mathbf 1_A=\varphi(L_U,L_V)`$ with a function $`\varphi`$ that depends on $`M`$, is nondecreasing in $`L_U`$ and nonincreasing in $`L_V`$. Moreover
$`U_m=R_U-L_U=p_U-2L_U`$ and $`V_m=p_V-2L_V`$. So

```math
V_m-U_m=(2L_U-p_U)-(2L_V-p_V),\qquad \mathbb E[V_m-U_m\mid M]=0. \tag{2}
```

**Lemma 5.** With $`P=p_U+1`$ and $`Q=p_V+1`$,

```math
\mathbb E\big[\mathbf 1_A(V_m-U_m)\mid M\big]\ \ge\ \Psi(M):=\min(P,Q)\,\Pr(A\mid M)\,\Pr(A^c\mid M).
```

*Proof.* Let $`X`$ be uniform on $`\{0,\dots,p\}`$ and $`q=\Pr(X\ge\tau)=(p+1-\tau)/(p+1)`$ with an integer $`0\le\tau\le p+1`$. If $`q\gt 0`$, then
$`\operatorname{Cov}(\mathbf 1_{X\ge\tau},2X)=q(\tau+p)-qp=q\tau=(p+1)q(1-q)`$. For $`q=0`$ both sides vanish. Given $`M`$ and $`L_V`$, the event $`A`$ has the form $`\{L_U\ge\tau\}`$.
With $`q_1=\Pr(A\mid M,L_V)`$ this gives $`\operatorname{Cov}(\mathbf 1_A,2L_U\mid M,L_V)=P q_1(1-q_1)`$. Since $`\mathbb E[2L_U\mid M,L_V]=p_U`$ is constant, $`\operatorname{Cov}(\mathbf 1_A,2L_U\mid M)=P\,\mathbb E[q_1(1-q_1)\mid M]`$.
In the same way, with $`q_2=\Pr(A\mid M,L_U)`$, $`\operatorname{Cov}(\mathbf 1_A,-2L_V\mid M)=Q\,\mathbb E[q_2(1-q_2)\mid M]`$. So by (2) the left side of the lemma equals

```math
P\,\mathbb E[\operatorname{Var}(\mathbf 1_A\mid M,L_V)\mid M]+Q\,\mathbb E[\operatorname{Var}(\mathbf 1_A\mid M,L_U)\mid M].
```

By the Efron-Stein inequality for the two independent variables $`L_U,L_V`$ the sum of the two expectations is at least $`\operatorname{Var}(\mathbf 1_A\mid M)`$. $`\square`$

By (2), $`\sqrt m\,a_n=\mathbb E[\mathbf 1_A(V_m-U_m)]`$. So

```math
\sqrt m\,a_n\ \ge\ \mathbb E\,\Psi(M),\qquad \Psi\ge0. \tag{3}
```

## 4. Cutting at the first minimum of $`U`$

Let $`m\ge3`$ be odd. Let $`T`$ be the first time at which $`U`$ attains its minimum on $`[0,m]`$. Fix an **even** $`t`$ with $`2\le t\le m-1`$. Consider
- block 1: both walks on $`[0,t-1]`$, with $`t-1`$ steps,
- the step number $`t`$ of both walks,
- block 2: both walks on $`[t,m]`$, with $`m-t`$ steps, heights measured from the values at time $`t`$.

Both blocks have odd length. They start at an even vertex. Even vertices are green. Quantities of block $`b`$ carry the index $`b`$, for example $`p_{U,b},L_{V,b},M_b`$. Put $`P_b=p_{U,b}+1`$ and $`Q_b=p_{V,b}+1`$.

**The event.** $`T=t`$ means $`U_k\gt U_t`$ for $`k\lt t`$ and $`U_k\ge U_t`$ for $`k\gt t`$. The first part says that step $`t`$ of $`U`$ is down and $`U_{t-1}`$ is the minimum of $`U`$ on $`[0,t-1]`$, that is $`R_{U,1}=0`$.
The second part says $`L_{U,2}=0`$. So

```math
\{T=t\}=\{R_{U,1}=0\}\cap\{x^U_t=-1\}\cap\{L_{U,2}=0\}. \tag{4}
```

**Definition.** Let $`F_1`$ be the largest $`l+1`$, $`0\le l\le p_{U,1}`$, such that in block 1 a red component meets a $`U`$-region of index at least $`l`$ and a $`V`$-region of index at most $`L_{V,1}`$. Put $`F_1=0`$ if there is no such $`l`$.
Let $`F_2`$ be the largest $`r+1`$, $`0\le r\le p_{U,2}`$, such that in block 2 a green component meets a $`U`$-region of index at most $`p_{U,2}-r`$ and a $`V`$-region of index at least $`L_{V,2}`$. Put $`F_2=0`$ if there is no such $`r`$.
By Lemma 1(c), $`F_b`$ is a function of $`(M_b,L_{V,b})`$.

**Lemma 6 (cut inequalities).** On $`\{T=t\}`$

```math
\Pr(A^c\mid M)\ge\frac{F_1(R_V+1)}{PQ},\qquad \Pr(A\mid M)\ge\frac{F_2(L_V+1)}{PQ},
```

```math
P=P_1+P_2,\qquad Q\le Q_1+Q_2,\qquad L_V\ge L_{V,1},\qquad R_V\ge R_{V,2}.
```

*Proof.* Pairs matched inside a block are matched in the whole walk. So the graph of each block is a subgraph of the whole graph, and $`p_V\le p_{V,1}+1+p_{V,2}`$. An unmatched down step of block 1 stays
unmatched in the whole walk, because its partner would be earlier. An unmatched up step of block 2 stays unmatched, because its partner would be later. This gives $`L_V\ge L_{V,1}`$ and $`R_V\ge R_{V,2}`$.
On $`\{T=t\}`$ all unmatched steps of $`U`$ in block 1 are down, step $`t`$ is a left record step of $`U`$, hence unmatched, and all unmatched steps of $`U`$ in block 2 are up. So $`p_U=p_{U,1}+1+p_{U,2}`$.

*First inequality.* Let $`F_1=l+1\ge1`$. There is a red component $`C`$ of block 1 that meets $`J^{U,1}_k`$ with $`k\ge l`$ and $`J^{V,1}_{k'}`$ with $`k'\le L_{V,1}`$. By Lemma 1(a), $`C`$ contains the first vertices of these two regions. The first vertex of $`J^{U,1}_k`$ comes
after exactly $`k`$ unmatched steps of block 1, all of them down and unmatched in the whole walk. Every step before it that is matched in block 1 is matched in the whole walk. So this vertex is the first vertex of $`J^U_k`$. In the same way the first vertex of
$`J^{V,1}_{k'}`$ is the first vertex of $`J^V_{k'}`$, since $`k'\le L_{V,1}`$. So in the whole graph a red component meets $`J^U_k`$ with $`k\ge l`$ and $`J^V_{k'}`$ with $`k'\le L_V`$. Take any pair of values $`(l',k'')`$ of the labels $`(L_U,L_V)`$ with $`l'\le l`$ and $`k''\ge L_V`$. For
the walks with structure $`M`$ and these labels the event $`A^*`$ holds, so $`A`$ fails by Lemma 3. There are $`(l+1)(p_V-L_V+1)=F_1(R_V+1)`$ such pairs among the $`PQ`$ equally likely ones (Lemma 2).

*Second inequality.* Let $`F_2=r+1\ge1`$. A green component of block 2 meets $`J^{U,2}_k`$ with $`k\le p_{U,2}-r`$ and $`J^{V,2}_{k'}`$ with $`k'\ge L_{V,2}`$. It contains the last vertices of these regions. After the last vertex of $`J^{U,2}_k`$ there are exactly $`p_{U,2}-k`$ unmatched steps of block 2,
all up and unmatched in the whole walk. So it is the last vertex of the region of $`U`$ with index $`p_U-(p_{U,2}-k)\le p_U-r`$. In the same way the other vertex is the last vertex of the region of $`V`$ with index $`p_V-(p_{V,2}-k')\ge p_V-R_{V,2}\ge p_V-R_V=L_V`$. So $`A`$ holds for all labels
$`(l',k'')`$ with $`l'\ge p_U-r`$ and $`k''\le L_V`$. These are $`(r+1)(L_V+1)`$ pairs. $`\square`$

Since $`\min(P,Q)/(PQ)^2=1/(PQ\max(P,Q))\ge1/(PQ(P+Q))`$, Lemma 6 gives on $`\{T=t\}`$

```math
\Psi(M)\ \ge\ \frac{F_1\,(L_{V,1}+1)\;F_2\,(R_{V,2}+1)}{D},\qquad D:=(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2). \tag{5}
```

**Removing the condition.** The right side of (5) is a function of $`(M_1,L_{V,1},M_2,L_{V,2})`$. The two blocks and step $`t`$ are independent. Given these four variables, $`L_{U,1}`$ and $`L_{U,2}`$ are independent and uniform (Lemma 2). So $`R_{U,1}=0`$ has conditional probability $`1/P_1`$ and $`L_{U,2}=0`$ has
conditional probability $`1/P_2`$. With (4)

```math
\mathbb E[\Psi\,\mathbf 1_{\{T=t\}}]\ \ge\ \frac12\,\mathbb E\Big[\frac{F_1(L_{V,1}+1)\,F_2(R_{V,2}+1)}{P_1P_2\,D}\Big], \tag{6}
```

where the expectation on the right is over two **unconditioned** independent blocks. Let $`A^*_1`$ be the event $`A^*`$ of block 1 and $`A_2`$ the event $`A`$ of block 2. If $`A_1^*`$ holds, then $`l=L_{U,1}`$ is admissible in the definition of $`F_1`$. If $`A_2`$ holds, then $`r=R_{U,2}`$ is admissible in the
definition of $`F_2`$. So

```math
F_1\ge(L_{U,1}+1)\mathbf 1_{A_1^*},\qquad F_2\ge(R_{U,2}+1)\mathbf 1_{A_2}. \tag{7}
```

**Lemma 7.** Let $`\eta=0.0379`$. For a block of odd length

```math
\mathbb E[\mathbf 1_{A^*}(L_U+1)(L_V+1)\mid p_U,p_V]\ge\eta(p_U+1)(p_V+1),\qquad \mathbb E[\mathbf 1_{A}(R_U+1)(R_V+1)\mid p_U,p_V]\ge\eta(p_U+1)(p_V+1).
```

*Proof.* The second bound is the first one after reversal, as in Lemma 4. Given $`(p_U,p_V)=(p,q)`$, the pair $`(L_U,L_V)`$ is uniform on the product set. Realise it as $`L_U+1=\lceil(p+1)x\rceil`$, $`L_V+1=\lceil(q+1)y\rceil`$ with $`x,y`$ independent and uniform on $`(0,1]`$. Then
$`(L_U+1)(L_V+1)\ge(p+1)(q+1)xy`$. By Lemma 4 the event $`B=A^*`$ has conditional probability $`\tfrac12`$. For every $`\lambda\in(0,1)`$ we have $`\mathbf 1_B\,xy\ge\lambda\mathbf 1_B-(\lambda-xy)_+`$, so

```math
\mathbb E[\mathbf 1_B\,xy]\ \ge\ \frac\lambda2-\mathbb E(\lambda-xy)_+ .
```

The product $`w=xy`$ has density $`-\ln w`$ on $`(0,1)`$. Hence $`\mathbb E(\lambda-xy)_+=\int_0^\lambda(\lambda-w)(-\ln w)\,dw=\tfrac34\lambda^2+\tfrac12\lambda^2\ln\tfrac1\lambda`$. For $`\lambda=\tfrac3{16}`$ the bound is
$`\tfrac3{32}-\tfrac{27}{1024}-\tfrac9{512}\ln\tfrac{16}3\gt 0.0379`$. $`\square`$

Insert (7) into (6). Condition on $`(p_{U,1},p_{V,1},p_{U,2},p_{V,2})`$, on which $`P_b`$, $`Q_b`$ and $`D`$ depend, and use Lemma 7 in both blocks, which are independent. This gives

```math
\mathbb E[\Psi\,\mathbf 1_{\{T=t\}}]\ \ge\ \frac{\eta^2}2\,\mathbb E[Y_t],\qquad Y_t=\frac{Q_1Q_2}{(P_1+P_2)(Q_1+Q_2)(P_1+P_2+Q_1+Q_2)}, \tag{8}
```

where $`P_1,Q_1`$ have the law of $`p+1`$ for a walk with $`t-1`$ steps, $`P_2,Q_2`$ that for a walk with $`m-t`$ steps, and all four are independent.

## 5. The moments and the constant

**Lemma 8.** For a walk with $`s`$ steps and $`p`$ unmatched steps

```math
\mathbb E[(p+1)^2]=3s+1,\qquad \mathbb E\Big[\frac1{p+1}\Big]=h(s):=2^{-s}\binom{s}{\lfloor s/2\rfloor},\qquad h(s)\le\sqrt{\frac{2}{\pi(s+1)}}\ \text{ for odd } s .
```

*Proof.* Given the matched pairs, $`W_s=p-2L`$ with $`L`$ uniform on $`\{0,\dots,p\}`$. So $`\mathbb E[W_s^2\mid p]=p(p+2)/3=((p+1)^2-1)/3`$, and $`\mathbb E W_s^2=s`$. This is the first identity. Also $`\Pr(R=0\mid p)=1/(p+1)`$, so $`\mathbb E[1/(p+1)]=\Pr(R=0)`$. $`R=0`$ means that the last height is
the minimum. By reversal this has the probability that the walk stays nonnegative. By the reflection principle that probability is $`\Pr(W_s\in\{0,1\})=h(s)`$. For $`s=2k-1`$, $`h(s)=4^{-k}\binom{2k}k=:y_k`$. The sequence $`ky_k^2`$ is increasing, because the ratio of
consecutive terms is $`(2k+1)^2/(4k(k+1))\gt 1`$, and it tends to $`1/\pi`$ by Stirling's formula. So $`y_k^2\le1/(\pi k)=2/(\pi(s+1))`$. $`\square`$

**Lower bound for $`\mathbb E[Y_t]`$.** By the Cauchy-Schwarz inequality $`\mathbb E[Y]\ge1/\mathbb E[1/Y]`$ for $`Y\gt 0`$. With $`P=P_1+P_2`$ and $`Q'=Q_1+Q_2`$,

```math
\frac1{Y_t}=P(P+Q')\Big(\frac1{Q_1}+\frac1{Q_2}\Big)=P^2\Big(\frac1{Q_1}+\frac1{Q_2}\Big)+P\Big(2+\frac{Q_1}{Q_2}+\frac{Q_2}{Q_1}\Big).
```

Put $`N=2n=m+1`$, $`t=2k`$, $`a=t=2k`$ and $`b=N-t=2(n-k)`$ with $`1\le k\le n-1`$. The blocks have $`a-1`$ and $`b-1`$ steps. By Lemma 8 and Jensen's inequality $`\mathbb E P_1^2\le3a`$, $`\mathbb E P_1\le\sqrt{3a}`$, $`\mathbb E[1/Q_1]\le\sqrt{2/(\pi a)}`$, and the same holds for block 2 with $`b`$. By independence, with
$`\sigma=\sqrt a+\sqrt b`$,

```math
\mathbb E\Big[\frac1{Y_t}\Big]\le3\sigma^2\sqrt{\frac2\pi}\,\frac{\sigma}{\sqrt{ab}}+\sqrt3\,\sigma\Big(2+\sqrt{\frac6\pi}\,\frac{a+b}{\sqrt{ab}}\Big).
```

Put $`g_k=\sqrt{ab}/N=\sqrt{k(n-k)}/n\in(0,\tfrac12]`$. Then $`a+b=N`$ and $`\sigma^2=N(1+2g_k)`$, so the right side equals $`\sqrt N\,\Phi(g_k)/g_k`$ with

```math
\Phi(g)=3\sqrt{\tfrac2\pi}\,(1+2g)^{3/2}+\sqrt3\,(1+2g)^{1/2}\Big(2g+\sqrt{\tfrac6\pi}\Big).
```

$`\Phi`$ is increasing, so $`\Phi(g_k)\le\Phi(\tfrac12)=\frac{18}{\sqrt\pi}+\sqrt6\lt 12.61`$. Therefore

```math
\mathbb E[Y_{2k}]\ \ge\ \frac{g_k}{12.61\sqrt{2n}} . \tag{9}
```

**Sum over the cut.** The events $`\{T=t\}`$ are disjoint and $`\Psi\ge0`$. Since $`\sqrt{u(1-u)}\ge2u(1-u)`$ on $`[0,1]`$,

```math
\sum_{k=1}^{n-1}g_k\ \ge\ \frac2{n^2}\sum_{k=1}^{n-1}k(n-k)=\frac{n^2-1}{3n}.
```

With (3), (8), (9) and $`\sqrt m\le\sqrt{2n}`$, for $`n\ge2`$,

```math
a_n\ \ge\ \frac1{\sqrt m}\sum_{k=1}^{n-1}\mathbb E[\Psi\,\mathbf 1_{\{T=2k\}}]\ \ge\ \frac1{\sqrt{2n}}\cdot\frac{\eta^2}{2}\cdot\frac{1}{12.61\sqrt{2n}}\cdot\frac{n^2-1}{3n}
=\frac{\eta^2}{12\cdot12.61}\Big(1-\frac1{n^2}\Big)\ \ge\ 9\cdot10^{-6}\Big(1-\frac1{n^2}\Big),
```

because $`0.0379^2/151.32\gt 9.49\cdot10^{-6}`$. For $`n=1`$ the event $`A`$ is $`V_1=1`$, so $`a_1=\tfrac12`$. For $`n\ge2`$ the factor $`1-1/n^2`$ is at least $`\tfrac34`$, so $`a_n\ge6.75\cdot10^{-6}`$. This proves the theorem. $`\blacksquare`$

## 6. Consequence for the dynamics

The chain of the problem chooses one of the two walks with probability $`\tfrac12`$ each and $`j`$ uniformly from $`\{0,\dots,m\}`$. For $`1\le j\lt m`$ it swaps the increments $`j`$ and $`j+1`$ of the chosen walk, for $`j=m`$ it negates the last increment, for $`j=0`$ it does nothing. It starts from the uniform law. Its transition
operator $`P`$ is self-adjoint on $`L^2`$ with norm at most one, because every move is an involution that preserves the uniform law. Let $`\varepsilon_m=\Pr(A_0\ne A_1)`$.

**Lemma 9 (one swap).** Let $`1\le j\le m-1`$, let $`U`$ have a valley at $`j`$ (step $`j`$ down, step $`j+1`$ up), and let $`U'`$ be $`U`$ after the swap of steps $`j`$ and $`j+1`$. Use either colouring. Consider the graph on the steps $`1,\dots,m`$ whose edges are the matched pairs of $`U`$ and of $`V`$. If
$`A(U,V)\ne A(U',V)`$, then the steps $`j`$ and $`j+1`$ lie in different components of this graph, and neither component is a cycle. (Two steps matched to each other in both walks count as a cycle.)

*Proof.* Reversal of both walks together with an exchange of the names of the colours turns $`A`$ into $`A^*`$, which is the complement of $`A`$. It maps valleys to valleys and $`j`$ to $`m-j`$. So we may assume that vertex $`j`$ is green. Let $`u=U_j`$. Then $`U_{j\pm1}=u+1`$, $`U'_j=u+2`$, and $`U'=U`$ elsewhere. Write $`i\equiv_Wi'`$ if
$`W_i=W_{i'}`$ and $`W`$ is not lower between $`i`$ and $`i'`$. Edges join equivalent vertices, and equivalent vertices are joined by a chain of edges. So the components are generated by the relations of the two walks. Green vertices have the parity of $`j`$, hence heights $`U\equiv u\pmod 2`$. Red ones have heights $`U\equiv u+1`$.

(i) *$`A(U',V)`$ implies $`A(U,V)`$.* Let $`i\equiv_{U'}i'`$ be distinct and green. In $`U'`$ vertex $`j`$ is a peak, so it is equivalent only to itself. So $`i,i'\ne j`$. If $`i\equiv_Ui'`$ fails, then $`j`$ lies strictly between them and their common height is larger than $`u`$. It is at most $`U_{j\pm1}=u+1`$, so it is $`u+1`$, which is a red height. So
$`i\equiv_Ui'`$, and every green component for $`(U',V)`$ lies in a green component for $`(U,V)`$. Let $`i`$ be a green left record of $`U'`$. Then $`i\ne j`$ because $`U'_j\gt U'_{j-1}`$. If $`i`$ is not a left record of $`U`$, then $`j\lt i`$ and $`u\le U_i\lt U'_{j-1}=u+1`$, so $`U_i=u`$. All heights of $`U`$ before $`i`$ except the one at $`j`$ are larger than $`u`$, so $`j`$ is a left
record of $`U`$ and $`i\equiv_Uj`$. In all cases the component of $`i`$ for $`(U,V)`$ contains a left record of $`U`$. The records of $`V`$ are the same. This proves (i).

So a change means that $`A(U,V)`$ holds and $`A(U',V)`$ fails. By Lemma 3, $`A^*(U',V)`$ holds and $`A^*(U,V)`$ fails.

(ii) *The red side.* For red vertices $`i\equiv_Ui'`$ implies $`i\equiv_{U'}i'`$, since $`U'\ge U`$ with equality at red vertices. If $`i\lt i'`$ are red, $`i\equiv_{U'}i'`$ holds and $`i\equiv_Ui'`$ fails, then as in (i) $`i\lt j\lt i'`$ and the common height is $`u+1`$, so $`i\equiv_Uj-1`$ and $`i'\equiv_Uj+1`$. So the red components for $`(U',V)`$ arise from those for $`(U,V)`$ by joining
the component $`R_-`$ of $`j-1`$ and the component $`R_+`$ of $`j+1`$. A red right record $`i`$ of $`U'`$ is a right record of $`U`$. Otherwise $`i\lt j`$ and $`u\le U_i\lt U'_{j+1}=u+1`$, so $`U_i=u`$, which is a green height. Now $`A^*(U',V)`$ holds through a red component $`C`$ that contains a right record of $`U'`$, hence of $`U`$, and a left record of $`V`$. $`A^*(U,V)`$ fails, so
$`C`$ is not a component for $`(U,V)`$. So $`R_-\ne R_+`$, $`C=R_-\cup R_+`$, and each of $`R_-`$ and $`R_+`$ contains a right record of $`U`$ or a left record of $`V`$.

(iii) *The green side.* Let $`C`$ be a green component for $`(U,V)`$ that contains a left record of $`U`$ and a right record of $`V`$. If $`j\notin C`$, then for $`i,i'\in C`$ the relation $`i\equiv_Ui'`$ implies $`i\equiv_{U'}i'`$, and every left record $`i\ne j`$ of $`U`$ is one of $`U'`$. So $`A(U',V)`$ would hold. Hence $`j\in C`$.

(iv) *Different components.* By the proof of Lemma 3 the component of the red vertex $`r(s)`$ is constant along the edges of the graph of steps. $`r(j)=j-1\in R_-`$ and $`r(j+1)=j+1\in R_+`$. So steps $`j`$ and $`j+1`$ are in different components of the graph of steps.

(v) *No cycle.* Suppose the component of step $`j`$ is a cycle. Draw step $`s`$ at the point $`s-\tfrac12`$ of the axis, and matched pairs $`(a,b)`$ of $`U`$ (of $`V`$) as semicircles over $`[a-\tfrac12,b-\tfrac12]`$ in the upper (lower) half plane. Matched pairs of one walk are nested or disjoint, so the cycle becomes a Jordan curve $`\zeta`$. The semicircle of a graph edge $`\{i,k\}`$
belongs to the matched pair $`(i+1,k)`$ of the same walk. It is concentric to the semicircle of this pair and has a larger radius. For any other matched pair $`(a,b)`$ of the walk the intervals $`[i+1,k]`$ and $`[a,b]`$ are nested or disjoint without common ends, so the semicircles over $`[i,k]`$ and $`[a-\tfrac12,b-\tfrac12]`$ do not meet. So edges of the graph on vertices do not meet $`\zeta`$.
The vertical ray upwards from a left record $`i`$ of $`U`$ does not meet $`\zeta`$. Otherwise $`a\le i\lt b`$ for a matched pair $`(a,b)`$ of $`U`$, and then $`U_i\gt U_{a-1}`$ with $`a-1\lt i`$. The ray upwards from a right record $`i`$ of $`U`$ does not meet $`\zeta`$, since $`a\le i\lt b`$ gives $`U_i\gt U_b`$. The same holds for the records of $`V`$ and the rays downwards.
So every vertex whose component contains a record of $`U`$ or $`V`$ lies in the unbounded part of the complement of $`\zeta`$. By (ii) and (iii) this applies to $`j-1\in R_-`$ and to $`j\in C`$. But the segment from $`j-1`$ to $`j`$ meets $`\zeta`$ exactly once, at $`j-\tfrac12`$, where $`\zeta`$ crosses the axis. So $`j-1`$ and $`j`$ lie on different sides of $`\zeta`$. Contradiction. For step $`j+1`$
use the vertices $`j`$ and $`j+1\in R_+`$. $`\square`$

**Lemma 10.** $`\varepsilon_m\to0`$ as $`m\to\infty`$.

*Proof.* Fix $`r\ge1`$ and let $`m\gt 2r+2`$. Call $`j`$ inner if $`r+1\le j\le m-1-r`$. At most $`2r+1`$ of the values $`j\in\{1,\dots,m\}`$ are not inner. Let $`j`$ be inner and let $`U`$ be the chosen walk. The swap changes $`U`$ only if $`U`$ has a peak or a valley at $`j`$, and it exchanges these two cases and preserves the law. So the probability that it changes $`A`$ equals
$`2\Pr(U\text{ has a valley at }j,\ A(U,V)\ne A(U',V))`$. By Lemma 9 this is at most $`2q_r`$. Here $`q_r`$ is the probability that in the graph of steps restricted to the window $`\{j-r,\dots,j+1+r\}`$ the steps $`j`$ and $`j+1`$ lie in different components and neither is a cycle. Indeed a matched pair inside the window is determined by the steps in the window, and if two steps are in one component, or a step is
in a cycle, for the restricted graph, then the same is true for the full graph. The number $`q_r`$ does not depend on $`j`$ and $`m`$. If $`V`$ is the chosen walk, apply the map $`(U,V)\mapsto(V',U')`$, where the prime now denotes reversal. It preserves the law, maps left records of $`U`$ to right records of the new second walk and right records of $`V`$ to left records of the new first walk, so it
preserves the event $`A`$ when the colours are carried along. It maps $`j`$ to $`m-j`$, which is again inner. So the same bound holds. Therefore

```math
\varepsilon_m\le\frac{2r+1}{m+1}+2q_r .
```

Now take two independent two-sided sequences of independent uniform signs on $`\mathbb Z`$ and the infinite graph of all matched pairs. Every step has one partner in each sequence, so each component is a finite cycle or a bi-infinite path. As $`r\to\infty`$, the events in the definition of $`q_r`$ (with the window around the steps $`0`$ and $`1`$) decrease to the event that the steps $`0`$ and $`1`$ lie in
different components and both components are infinite. By Theorem 1 of Curien, Kozma, Sidoravicius and Tournier (arXiv:1701.01083) almost surely there is at most one infinite path. So $`q_r\to0`$. Let first $`m\to\infty`$ and then $`r\to\infty`$. $`\square`$

**Proof of the corollary.** Write $`f=f(0)`$ and let $`\nu`$ be the spectral measure of $`f`$ for $`P`$, a measure on $`[-1,1]`$ with total mass $`\|f\|^2=\tfrac14`$. Then

```math
\Pr(A_0\cap A_t)-\tfrac14=\langle P^tf,f\rangle=\int\lambda^t\,d\nu(\lambda),
```

since $`\Pr(A)=\tfrac12`$ by Lemma 4.

*Even times.* This step is the inequality given in the statement of the problem. Let $`t=2s`$. Then $`\langle P^{2s}f,f\rangle=\|P^sf\|^2`$. We have $`\|S\|^2=2`$ and $`\mathbb E[(S(s)-S(0))^2]=4(1-c_n(s))`$. The cross terms vanish because the sign change $`V\mapsto-V`$ preserves the law of the chain. So
$`\langle P^sf,S\rangle=\mathbb E[f(0)S(s)]\ge a_n-\tfrac12\cdot2\sqrt{1-c_n(s)}`$, and by the Cauchy-Schwarz inequality

```math
\|P^sf\|^2\ \ge\ \tfrac12\Big(\max\{0,\,a_n-\sqrt{1-c_n(s)}\}\Big)^2. \tag{10}
```

*Monotonicity of $`c_n`$.* For a linear function $`\sum_ix_i\xi_i`$ of the increments $`\xi_i`$ of $`U`$, one step of the chain acts on $`x\in\mathbb R^m`$ as $`K=I-D/(2(m+1))`$ with $`x^\top Dx=\sum_{i\lt m}(x_i-x_{i+1})^2+2x_m^2`$. Since $`0\le x^\top Dx\le4|x|^2`$, the eigenvalues of $`K`$ lie in $`[1-\tfrac2{m+1},1]\subset[0,1]`$. With $`x=(1,\dots,1)`$ we get $`c_n(s)=x^\top K^sx/m`$. This is nonincreasing in $`s`$.

*Odd times.* $`\nu((-\infty,0))\le\int(1-\lambda)\,d\nu=\langle(I-P)f,f\rangle=\tfrac12\mathbb E[(f(1)-f(0))^2]=\tfrac12\varepsilon_m`$. For odd $`t`$

```math
\int\lambda^td\nu\ \ge\ \int_{\lambda\ge0}\lambda^{t+1}d\nu-\nu((-\infty,0))\ \ge\ \int\lambda^{t+1}d\nu-2\nu((-\infty,0))\ \ge\ \|P^{(t+1)/2}f\|^2-\varepsilon_m .
```

*Conclusion.* Let $`c_n(t(n))\to1`$ and $`s=\lceil t(n)/2\rceil\le t(n)`$. Then $`c_n(s)\ge c_n(t(n))\to1`$. By (10), and by Lemma 10 for odd $`t(n)`$, $`\liminf(\Pr(A_0\cap A_{t(n)})-\tfrac14)\ge\tfrac12(\liminf a_n)^2\gt 0`$. $`\blacksquare`$

### 6.1 The chain as printed in Wei's paper

Section 2.4 of arXiv:2610.03730 defines peaks and valleys of a walk $`S_0,\dots,S_{N}`$ with $`N=2n`$ steps. Position $`N`$ always counts as a peak (if $`S_N\gt S_{N-1}`$) or a valley (if $`S_N\lt S_{N-1}`$). The chain of Section 4 there chooses $`p\in\{1,\dots,N\}`$ uniformly and one of the two walks with
probability $`\tfrac12`$ each, and it exchanges peak and valley at $`p`$ in this walk if there is one. For $`p\lt N`$ this is the swap of the steps $`p`$ and $`p+1`$. For $`p=N`$ it is the negation of the last step. The differences to the chain of the problem are:
- the walks have $`N=m+1`$ steps, while the box and the event $`A`$ use only the first $`m=2n-1`$ steps,
- there is no idle move, and each position has probability $`1/N`$.

*Proof of Corollary 2.* Write $`\hat P`$ for the transition operator, $`\hat U,\hat V`$ for the walks with $`N`$ steps, $`\hat S=(\hat V_N-\hat U_N)/\sqrt N`$, $`\hat c_n(t)=\mathbb E[\hat U_N(0)\hat U_N(t)]/N`$ and $`\hat\varepsilon=\Pr(A_0\ne A_1)`$. Every move is an involution that preserves the uniform law, so $`\hat P`$ is self-adjoint with
norm at most one. The last steps of both walks are independent of $`A`$ and have mean zero. So

```math
\mathbb E[f\hat S]=\frac{\mathbb E[f(V_m-U_m)]}{\sqrt N}=\sqrt{\tfrac{m}{m+1}}\;a_n .
```

Also $`\|\hat S\|^2=2`$ and $`\mathbb E[(\hat S(s)-\hat S(0))^2]=4(1-\hat c_n(s))`$. As for (10), $`\|\hat P^sf\|^2\ge\tfrac12\big(\max\{0,\sqrt{m/(m+1)}\,a_n-\sqrt{1-\hat c_n(s)}\}\big)^2`$.
On linear functions of the steps of $`\hat U`$ one move acts as $`I-\hat D/(2N)`$ with $`x^\top\hat Dx=\sum_{i\lt N}(x_i-x_{i+1})^2+2x_N^2\le4|x|^2`$. The eigenvalues lie in $`[1-\tfrac2N,1]\subset[0,1]`$, so $`\hat c_n`$ is nonincreasing.
For the single move, call $`p`$ inner if $`r+1\le p\le m-1-r`$, as in Lemma 10. At most $`2r+2`$ positions in $`\{1,\dots,N\}`$ are not inner. An inner move only changes steps of the box, and the proof of Lemma 10 bounds its probability of changing $`A`$ by $`2q_r`$. So $`\hat\varepsilon\le(2r+2)/N+2q_r`$, and
$`\hat\varepsilon\to0`$. The steps "Odd times" and "Conclusion" above use only these facts, so they apply without change. Since $`m/(m+1)\to1`$, the same lower bound results. For $`t(n)=0`$ the probability is $`\tfrac12`$. $`\blacksquare`$

## 7. What is known and what is new

- Known: $`\Pr(A)=\tfrac12`$ and the duality (arXiv:2212.00534, Proposition 2.1, and arXiv:2610.03730, Eq. (2.2)), the Efron-Stein inequality, the elementary walk identities, the inequality (10) and its use against Conjecture 3 at even times (statement of the problem and its review thread, public issue #15997),
  the uniqueness of the infinite path (arXiv:1701.01083, Theorem 1).
- New here: the bound $`a_n\ge c\gt 0`$, the conditional monotonicity given the matched pairs with the covariance inequality of Lemma 5, the cut at the first minimum (Lemma 6) that gives two independent opposite crossings, and the extension of the consequence for the dynamics to odd times (Lemmas 9 and 10) and to the chain as printed in Wei's paper (Section 6.1).
- Section 2.5 of arXiv:2212.00534 states that no positive association (FKG) inequality is known for these crossings and asks for one (Question 2.2). The monotonicity used here is conditional on the matched pairs and concerns only the signs of the unmatched steps. It does not answer that question.
- A partial result on this problem by another contributor, public issue #18614 (posted 2027-01-01, 18:22 UTC, after this work was finished), proves that $`a_n\gt 0`$ for every n and that the limit inferior of $`(\log n)\ a_n`$ is above 1/300. That bound tends to zero. The bound here does not depend on n, so it settles the question. The two works are independent.
- Not settled: the value or the existence of $`\lim a_n`$.
