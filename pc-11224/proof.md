# The correction exponent of stirred Navier-Stokes flow at leading order in large dimension

## 0. Statement

**Model.** Incompressible Navier-Stokes flow in d dimensions, transverse Gaussian force, white in time, with
$`\langle f_i f_j\rangle(t,k) = \delta(t) P_{ij}(k) D_0 k^{4-d-2\epsilon}\theta(k-m)`$, $`P_{ij}(k)=\delta_{ij}-k_ik_j/k^2`$, viscosity $`\nu_0`$, $`D_0=g_0\nu_0^3`$,
$`u_0=g_0S_d/(2\pi)^d`$ ($`S_d`$ is the area of the unit sphere). The sharp infrared cutoff m is the one of arXiv 2406.14575, eq. (9).

**Renormalised coupling.** Let $`-p^2\nu_T`$ be the coefficient of $`p^2`$ at $`p\to0`$, zero frequency, in the one-particle irreducible response function
(trace over the external index divided by d-1). So $`\nu_T`$ is the effective viscosity. Put $`\nu=\nu_T|_{m=\mu}`$ and

```math
u=u_0\nu_0^3\mu^{-2\epsilon}/\nu^3 ,\qquad \beta(u,\epsilon)=\mu\partial_\mu u|_{u_0,\nu_0}=-u(2\epsilon-3\gamma_\nu),\qquad \gamma_\nu=-\mu\partial_\mu\ln\nu .
```

This is the scheme of arXiv 2406.14575, eq. (11), (14), (20). At tree level u is the stirring amplitude divided by the cube of the viscosity.
All objects are formal power series in the coupling.

**Leading term.** For fixed $`\epsilon\gt 0`$ every coefficient of $`\nu_T/\nu_0`$ as a series in $`u_0m^{-2\epsilon}`$ has a limit as $`d\to\infty`$ (Lemma 1). The leading term of
$`\gamma_\nu`$ and $`\beta`$ is built from these limits, and $`\epsilon`$ is expanded afterwards. This is the order used in arXiv 2610.01507 and 2406.14575.

**Theorem 1 (closed equation).** At leading order, with $`\phi(D)=u_0\nu_0^3\int_m^\infty k^{3-2\epsilon}e^{-k^2D}dk`$, let D solve, as a formal power series in $`u_0`$,

```math
D''(\tau)=2\tau\phi(D(\tau)),\quad D(0)=0,\quad D'(0)=2\nu_0 .
```

Then $`\nu_T=D'(\infty)/2`$.

**Theorem 2 (exponent).** The leading term of $`\beta`$ is a formal power series in u whose coefficients are analytic in $`\epsilon`$ near 0. Its non-trivial zero
$`u^*(\epsilon)`$ that vanishes at $`\epsilon=0`$ is unique, and $`\omega=\partial_u\beta(u^*)`$ is the root with $`\omega(0)=0`$ of

```math
3\omega^2-2(3+\epsilon)\omega+4\epsilon(3-\epsilon)=0,\qquad\text{that is}\qquad \omega=1+\frac{\epsilon}{3}-\frac13\sqrt{9-30\epsilon+13\epsilon^2} .
```

The same holds for every coupling $`u'=u(1+\sum_{n\ge1}c_n(\epsilon)u^n)`$ with $`c_n`$ regular at $`\epsilon=0`$.

**Corollary (the answer is no).** Write $`\omega=2\epsilon+\frac23\epsilon^2f(x)`$ with $`x=\epsilon/3`$. Inserting this in the quadratic equation gives

```math
f=1+5xf+3x^2f^2 ,
```

so f has positive integer coefficients 1, 5, 28, 170, 1093, 7325, ... The conjectured fraction $`2\epsilon+(6\epsilon^2-10\epsilon^3)/(9-30\epsilon+22\epsilon^2)`$ has 1, 5, 28, 170, 1084, 7100, ...
The coefficient of $`\epsilon^6`$ in $`\omega`$ is $`\frac23\cdot1093/81=2186/243`$, and the fraction has $`2168/243`$. So the two series differ first at order 6.
There is also a reason that needs no coefficient: $`9-30\epsilon+13\epsilon^2`$ has two different zeros, so $`\omega`$ is not a rational function.

*Check of the equation for f.* With $`\epsilon=3x`$ and $`\omega=6x(1+xf)`$ the quadratic equation divided by 36x reads
$`3x(1+xf)^2-(1+x)(1+xf)+1-x=0`$. Expanding and dividing by x gives $`1+5xf+3x^2f^2-f=0`$.

Section 1 proves that all momenta may be taken orthogonal. Section 2 removes the pressure terms. Section 3 sums the remaining diagrams. Section 4 does the
renormalisation group. Units: $`\nu_0=1`$ in Sections 1 to 3 where it is not written.

## 1. The limit of large dimension

**Diagrams.** Iterate $`\partial_tv=\nu_0\Delta v-P(v\cdot\nabla)v+f`$. In Fourier space a node w of the iteration has an advecting child c and a carried child c', and

```math
V_w=P(K_w)[-i(K_{c'}\cdot V_c)V_{c'}] ,\qquad K_w=K_c+K_{c'} . \tag{1}
```

Since $`K_c\cdot V_c=0`$ one may write $`K_w\cdot V_c`$ in place of $`K_{c'}\cdot V_c`$. A diagram with n loops for the irreducible response function is an ordered binary tree with 2n nodes, one external leaf (momentum p),
and 2n noise leaves joined in n pairs. A pair is called a chord. Chord i carries momentum $`k_i`$ into one leaf and $`-k_i`$ into the other. The root has the latest time. After integration over the noise times a chord is a line
$`\frac12D_0k^{2-d-2\epsilon}P(k)e^{-k^2|t-t'|}`$ between two nodes, and the edge from node w to its parent is a line $`P(K_w)e^{-K_w^2(t-t')}`$. If $`K_w`$ vanishes identically for a node (closed subtree) the diagram is zero,
because the factor $`K_w\cdot V_c`$ in (1) is zero. Irreducible means that no edge below the root carries exactly p.

Fix the order of the 2n times and integrate over their differences at zero frequency. This gives $`\prod_{j=1}^{2n-1}E_j^{-1}`$. Here $`E_j`$ is the sum of $`|K_l|^2`$ over the lines l that cross the j-th cut (the j-th interval between
consecutive times). Every cut is crossed by a line that contains some $`k_i`$. Otherwise the crossing edges would carry only p or 0. With $`r_i=|k_i|`$ the factors $`S_d/(2\pi)^d`$, $`D_0`$ and $`r^{d-1}r^{2-d-2\epsilon}`$ combine to $`u_0r^{1-2\epsilon}dr`$. So the contribution of one diagram and one time order to $`\nu_T`$ is

```math
2^{-n}u_0^n\int_{[m,\infty)^n}A_d(r)\prod_ir_i^{1-2\epsilon}dr_i ,
```

where $`A_d(r)`$ is the average over the directions of the $`k_i`$ of the coefficient of $`p^2`$ (with sign) of the normalised trace of the integrand.

**Lemma 1.** Fix a diagram with n loops and a time order. There are $`C`$ and $`d_n`$ such that $`|A_d(r)|\le C\prod_ir_i^{-2}`$ for all $`d\ge d_n`$ and all r in $`[m,\infty)^n`$. For every r, $`A_d(r)\to A_\infty(r)`$ as $`d\to\infty`$, where
$`A_\infty`$ is the value of the integrand at pairwise orthogonal $`p,k_1,\dots,k_n`$ and for an external unit vector $`e_0`$ orthogonal to all of them (in the external leaf, and read off at the root). Hence for $`\epsilon\gt 0`$ the integral converges absolutely and tends to the same integral with $`A_\infty`$.

*Proof.*

**(a) Tensor structure.** By (1) the index of the carried child passes through the node, and the index of the advecting child is contracted with $`K_w`$. So the integrand is a product of chains. A chain is a product of projectors that ends at two
vectors $`K_w,K_{w'}`$. There are two further possibilities for the external indices. Either one chain runs from the external leaf to the root, and it contributes $`\mathrm{Tr}(P\cdots P)/(d-1)`$ on $`p^\perp`$, which is at most 1. Or the external leaf and the root lie on two different chains, each ends at one vector K, and the
normalised trace is at most $`|K||K'|/(d-1)`$. Each node vector $`K_w`$ occurs exactly once. No closed index loop exists. So the integrand is bounded by $`\prod_w|K_w|\prod_jE_j^{-1}`$, and the root contributes $`|p|`$.

**(b) Negative moments.** Let x be uniform on the sphere of radius r in $`R^d`$, a any fixed vector, $`M\ge0`$ and $`d\ge M+2`$. Then $`E|x+a|^{-M}\le C_Mr^{-M}`$ with $`C_M`$ independent of a and d. Indeed $`|x+a|`$ is at least the length $`r(1-c^2)^{1/2}`$ of the part of x orthogonal to a,
where c is a cosine with density proportional to $`(1-c^2)^{(d-3)/2}`$. So the moment is at most $`r^{-M}B(\frac12,\frac{d-1-M}2)/B(\frac12,\frac{d-1}2)`$. This quotient of Beta functions is finite for $`d\ge M+2`$ and tends to 1 as $`d\to\infty`$, so it is bounded.

**(c) Sizes, runs, components.** By symmetry of the labels assume $`r_1\le\dots\le r_n`$. The index of a line is the largest i such that $`k_i`$ occurs in its momentum, and 0 if none occurs. External legs have index 0. Fix i in 1..n and call lines of index at least i heavy, the others light. Let $`c=n-i+1`$, the number of heavy chords. Let
$`G_i`$ be the set of cuts that are crossed by a heavy line. A run is a maximal set of consecutive cuts of $`G_i`$. A run with $`\ell`$ cuts has $`\ell+1`$ nodes in its closed time interval, and different runs have different nodes, because a light cut lies between them. The heavy lines and their end nodes form a graph. Let X be a connected component of it with $`v`$ nodes, $`c_X`$ chords,
$`o`$ nodes with a light outgoing edge and $`in`$ light incoming legs (light chord ends and external leaf included). Each node has three legs, and one of them is its outgoing edge. The heavy lines of X are its $`v-o`$ heavy outgoing edges and its chords. Counting legs gives $`3v=2(v-o)+2c_X+in+o`$, that is

```math
v=2c_X+in-o. \tag{2}
```

The time span of X lies in one run. Always $`o\ge1`$, because the edge out of the latest node of X is light.

*in = 0 is impossible.* The subtree below a node of X with a light outgoing edge would contain only heavy chords. Its momentum has no light part because in = 0, and no heavy part because the edge is light. So it vanishes identically and the diagram is excluded. If the node is the root, the external leaf is below it and is a light leg.

*in = 1 implies o = 1, and the outgoing momentum equals the incoming one.* Follow the path from the single light leg upwards. It leaves X at a first node $`w_1`$ with a light outgoing edge, and it cannot enter X again, since that would be a second light leg. Another node $`w_2`$ of X with a light outgoing edge has then only nodes of X and heavy chords below it, and its momentum vanishes identically as before. So $`o=1`$. The outgoing momentum is the
incoming one plus heavy terms, and the heavy terms cancel because the edge is light.

**(d) Degree.** Bound the vector of node w by $`|K_w|\le n r_{\mathrm{index}}`$ and $`E_j`$ from below by the square of the momentum of a line of largest index $`s(j)`$ in the cut. By (b) the latter acts like $`r_{s(j)}^2`$ (see (f)). Write the product of these sizes with $`t_1=r_1`$, $`t_i=r_i/r_{i-1}\ge1`$ as $`\prod_it_i^{e_i}`$. Then $`e_i`$ is the number of
nodes with heavy outgoing edge minus twice the number of cuts in $`G_i`$. For one run with components $`X_1,\dots,X_q`$ and y further nodes in its time interval, $`\ell=\sum v_X+y-1`$, and by (2) its contribution to $`e_i`$ is

```math
\sum(v_X-o_X)-2\ell=2-2y-\sum(v_X+o_X)=2-2y-\sum_X(2c_X+in_X). \tag{3}
```

Since $`in_X\ge1`$, this is at most $`-2\sum c_X`$, except when $`y=0`$, $`q=1`$, $`in=1`$. Then it is $`-2c_X+1`$. Such a run is called bad at i. It is a self-energy insertion with $`2c_X`$ nodes and external momentum $`K_\beta`$, the momentum of its light leg.

**(e) Bad runs gain a factor.** Let $`\beta`$ be a set of consecutive cuts that is a run of $`G_i`$ exactly for $`i_-\lt i\le i_+`$. Here $`i_-`$ is the largest index in the two adjacent cuts (0 if there is none). If $`\beta`$ is bad at i and $`i_-\lt i'\lt i`$, then it is bad at i'. Indeed all nodes of $`\beta`$ belong to X, more lines are heavy at i', and the
light leg stays light, because its line crosses a cut adjacent to $`\beta`$ or is external. So $`\beta`$ is bad exactly for $`i_-\lt i\le i_2`$ with some $`i_2=i_2(\beta)`$, and $`K_\beta`$ has index at most $`i_-`$. At $`i=i_2`$ all lines between nodes of $`\beta`$ are heavy (a light one would be a second light leg), so their index is at least $`i_2`$. Two bad sets are nested or disjoint. If $`\beta'\subset\beta`$ is strict, then $`\beta'`$ is
not a run at $`i_2(\beta)`$, so $`i_2(\beta)\le i_-(\beta')`$. The set of all cuts is bad at i = 1, with $`K=p`$ and $`i_-=0`$.

Let $`F_\beta`$ be the reflection $`k_c\to-k_c`$ for all chords c in $`\beta`$. It preserves the average over directions. These chords occur only in lines between nodes of $`\beta`$: the path from a leaf of c to the meeting point with its partner stays in X, and the outgoing momentum $`K_\beta`$ does not contain $`k_c`$. Inside $`\beta`$ replace $`K_\beta`$ by $`\lambda_\beta K_\beta`$ in all lines and node vectors, except in the
vector of the top node, whose outgoing edge is $`K_\beta`$ itself. Projectors and energies are even. There are $`2c_X-1`$ other node vectors, an odd number. Hence $`F_\beta`$ acts on the integrand as $`\lambda_\beta\to-\lambda_\beta`$ together with a change of sign, and averaging over $`F_\beta`$ replaces the integrand G by

```math
\tfrac12[G(\lambda_\beta=1)-G(\lambda_\beta=-1)]=\tfrac12\int_{-1}^1\partial_{\lambda_\beta}G\,d\lambda_\beta .
```

The parity argument is unchanged when parameters $`\lambda_{\beta'}`$ of other bad sets are present, because all node vectors stay linear forms in the momenta. So all bad sets can be treated together, and $`A_d`$ is the average of $`\prod_\beta\frac12\int d\lambda_\beta\partial_{\lambda_\beta}G`$. For the set of all cuts the top vector is p and $`K_\beta=p`$. This gives the factor $`|p|^2`$, and what remains after division by $`|p|^2`$ is bounded
uniformly for $`|p|\le m`$ by the next step. So the limit $`p\to0`$ exists by dominated convergence and is the derivative at p = 0.

**(f) Bound.** Put $`r_0=1`$ and $`g_\beta=r_{i_-(\beta)}/r_{i_2(\beta)}`$, where for the set of all cuts the vector $`p/|p|`$ replaces $`K_\beta`$. For a nonempty set B of bad sets that all contain the line l between two of their nodes, B is nested, $`\beta_1\subset\dots\subset\beta_q`$, and $`\prod_{\beta\in B}\partial_{\lambda_\beta}K_l`$ is, up to factors $`\lambda`$ of modulus at most 1 and a sign, the vector $`K_{\beta_q}`$ or its $`\lambda`$-version. So it is at most $`Cr_{i_-(\beta_q)}`$. By (e) the numbers
$`r_{i_-(\beta_a)}/r_{i_2(\beta_{a+1})}`$ are at least 1, therefore

```math
\Big|\prod_{\beta\in B}\partial_{\lambda_\beta}K_l\Big|\le C r_{i_2(\beta_1)}\prod_{\beta\in B}g_\beta . \tag{4}
```

For other B the derivative is 0. Also $`i_2(\beta_1)`$ is at most the index of l and at most $`s(j)`$ for every cut j in $`\beta_1`$. The function $`P(K)`$ is homogeneous of degree 0 and smooth for $`K\ne0`$, and $`1/E_j`$ is homogeneous of degree -2 and smooth as a function of the vector of all $`K_l`$ in the cut. So their derivatives of order q are bounded by $`C\prod|h_a|/|K|^q`$ and $`C\prod|h_a|/E_j^{1+q/2}`$, where $`h_a`$ are the increments.
With (4) every derivative with respect to $`\lambda_\beta`$ costs at most a factor $`Cg_\beta`$ relative to the sizes in (d), times powers of $`1+r_{\mathrm{index}(l)}/|K_l|`$. In $`K_l`$ the momentum of largest index has coefficient 1 or -1 for all $`\lambda`$, because the $`\lambda`$-dependent part has a smaller index. By (b), applied to the direction of this momentum with the others fixed, and by Hölder's inequality, the average of the product of these powers is bounded for
$`d\ge d_n`$. The result is

```math
|A_d(r)|\le C\prod_it_i^{e_i}\prod_\beta g_\beta=C\prod_it_i^{e_i'},\qquad e_i'=e_i-\#\{\beta\text{ bad at }i\}\le-2(n-i+1).
```

For i = 1 there is one run, $`e_1=(2n-1)-2(2n-1)=1-2n`$ and $`e_1'=-2n`$ exactly. Since $`t_i\ge1`$ for $`i\ge2`$, the bound is $`C\prod_it_i^{-2(n-i+1)}=C\prod_ir_i^{-2}`$.

**(g) Pointwise limit.** For fixed r the cosines between $`p,k_1,\dots,k_n`$ tend to 0 in probability. Split the trace over $`p^\perp`$ into the span of the momenta and its complement. The integrand becomes $`F_0(\Gamma)+F_1(\Gamma)/(d-1)`$, where $`\Gamma`$ is the Gram matrix and $`F_0`$ comes from the complement, on which all projectors are the identity. This is the prescription with $`e_0`$.
Both functions are continuous near the orthogonal configuration, because no $`K_l`$ and no $`E_j`$ vanishes there. By (b) the integrand has bounded moments of order 2, so it is uniformly integrable and the averages converge to $`F_0`$ at the orthogonal configuration. The derivative in p at p = 0 along $`p/|p|`$ is the coefficient of $`p^2`$ of the orthogonal value, because the root vector p supplies one factor and the remaining vector at p = 0 is a combination of the $`k_i`$,
which is orthogonal to p.

The dominating function $`C\prod r_i^{-2}\cdot r_i^{1-2\epsilon}`$ is integrable on $`[m,\infty)^n`$ for $`\epsilon\gt 0`$. This proves the lemma. $`\square`$

*Remark.* The source papers take the rule of orthogonal momenta as the leading term in d and give no bound (arXiv 2406.14575, Section 4, and arXiv 2610.01507, text at eq. 7). With that definition Sections 2 to 4 give the answer without Lemma 1. Lemma 1 proves that the rule is the true limit of each coefficient. `verify.py` tests identity (3), the list of exceptions and $`in\ge1`$ through (3) for all diagrams, time orders and size orders with up to three loops. It also computes $`A_d`$ at finite d for all two-loop diagrams and time orders (floating point quadrature). In the larger run `runs/finite_d.log`, with d from 10 to 2000 and momentum ratios up to 1000, $`|A_d|r_1^2r_2^2`$ stays at or below 0.1250 up to rounding and $`|A_d-A_\infty|`$ decreases like 1/d.

## 2. Pressure terms and cycles vanish

From now on p, $`k_1,\dots,k_n`$ are orthogonal, and $`e_0`$ is orthogonal to all of them. Put $`k_0=p`$. Set $`U_w=(K_2\cdot V_1)V_2+(K_1\cdot V_2)V_1`$ for the sum over the two orders of the children 1, 2 of w. With $`K_1\cdot V_1=K_2\cdot V_2=0`$ one finds $`K_w\cdot U_w=2(K_2\cdot V_1)(K_1\cdot V_2)`$, so

```math
V_w\propto U_w-2\frac{(K_2\cdot V_1)(K_1\cdot V_2)}{K_w^2}K_w . \tag{5}
```

The first part is called T and the second L. For a single order of the children the L part is one half of the one in (5). Expand (5) from the root downwards. In every term each node is of type T, with one advecting and one carried child, or of type L. At the root only T contributes, because the component along $`e_0`$ is read off.
For chord i the two leaves carry the same polarisation vector $`e_i`$, summed over $`P(k_i)`$. In every term $`e_i`$ is contracted twice with momenta, say with $`A=\sum A_jk_j`$ and $`B=\sum B_jk_j`$, or a contraction of $`e_0`$ with a momentum occurs and the term is zero. The sum over polarisations is

```math
A\cdot P(k_i)B=\sum_{j\ne i}A_jB_j|k_j|^2 . \tag{6}
```

Choose one j for every chord i and call it the parent $`a(i)\in\{0,\dots,n\}\setminus\{i\}`$. The restriction $`a(i)\ne i`$ is the transversality of the force. A term with a choice of parents is called a configuration if its value is not zero. Then $`k_{a(i)}`$ occurs in both momenta that are contracted with $`e_i`$.

**Lemma 2.** In every configuration the graph with vertices 0..n and edges $`i-a(i)`$ is a tree with root 0, and no node is of type L.

*Proof.* *Tree.* Suppose a set C of chords is a connected component of the graph that does not contain 0. Colour leaves by whether their chord is in C. The external leaf has label 0 and is not in C. Let w be a node, as low as possible, whose subtree has both colours. Its children have subtrees of one colour each, and the two colours differ. In type T one factor $`K_{c'}\cdot V_c`$ occurs, in type L both such factors occur. Take one of them. If $`V_c`$ is a multiple of $`e_i`$, then
$`a(i)`$ occurs in $`K_{c'}`$, so i and a(i) have different colours. This contradicts that C is a component. If $`V_c`$ is a multiple of $`e_0`$, the factor is zero. If $`V_c`$ is a multiple of $`K_x`$ from a node x of type L in the subtree of c, then $`K_x`$ and $`K_{c'}`$ have no chord in common and the factor is zero. So the graph is connected. It has n+1 vertices and n edges, so it is a tree. Following parents from any chord never ends before 0 and cannot run in a cycle, so 0 is the root.

*Descendants.* Let x be a leaf or a node such that x and all nodes below it have type T. Then $`V_x`$ is a multiple of $`e_j`$ for one leaf below x. Claim: every chord with a leaf below x is j or a descendant of j, and if the external leaf is below x then j = 0. The first part is clear for j = 0. Both parts are true for a leaf. If x has the advecting child c with $`V_c\propto e_i`$ and the carried child c' with $`V_{c'}\propto e_j`$, then $`a(i)`$ occurs in $`K_{c'}`$, so $`a(i)`$ is j or a descendant of j by induction. So i is a
strict descendant of j, and by induction every chord with a leaf below c is i or a descendant of i. Here a(i) = 0 is allowed. It means that the external leaf is below c', and then j = 0 by induction. This proves the first part. For the second part let the external leaf be below x. If it is below c, then $`V_c\propto e_0`$ by induction and the factor $`K_{c'}\cdot e_0`$ is zero, so there is no configuration. So it is below c', and $`V_x\propto V_{c'}\propto e_0`$, that is j = 0. This proves the claim.

*No L.* Suppose there is a node of type L and let w be a lowest one. Its children satisfy $`V_1\propto e_i`$ and $`V_2\propto e_j`$. The factor $`K_2\cdot V_1`$ shows that a(i) occurs in $`K_2`$, so a(i) is j or a descendant of j (if a(i) = 0, the external leaf is below child 2 and j = 0 by the second part of the claim), and i is a strict descendant of j. The factor $`K_1\cdot V_2`$ shows in the same way that j is a strict descendant of i. This is impossible in a tree, also when i = j. If one of the vectors is $`e_0`$ its factor is zero. $`\square`$

So at leading order the projector in (1) can be dropped inside the response function. Only the transversality of the force remains.

*Remark on earlier statements.* Fournier, Frisch and Rose (J. Phys. A 11, 187, 1978) state in the abstract that the incompressibility constraint does not drop out in infinite dimensions, and arXiv 0809.1289 repeats this for the velocity correlation function. There is no contradiction. The lemma concerns the response function at order $`p^2`$ only. Transversality is used, in $`a(i)\ne i`$ and in $`K_1\cdot V_1=0`$. We make no
statement about correlation functions. `verify.py` evaluates all diagrams up to three loops with the full projectors and finds that the L terms vanish in each of them.

## 3. Summation

Each chord with parent 0 gives a factor $`p^2`$ by (6). At order $`p^2`$ exactly one chord has parent 0. Call it chord 1. All energies are taken at p = 0. By Lemma 2 the value of a configuration is a product of a factor -i for each node, a factor $`A_{a(i)}B_{a(i)}|k_{a(i)}|^2`$ for each chord i, and the exponentials.

**Paths.** Restore the noise times. Chord c has a noise time $`s_c`$, from which two lines start. The two paths of c go from its two leaves up to the node where they meet, at time $`T_c`$. These are exactly the lines that contain $`k_c`$, with coefficient +1 on one path and -1 on the other. Points on the paths are given by a side $`\sigma\in\{1,2\}`$ and an age $`a\in(0,\rho_c)`$ counted back from $`T_c`$, with $`\rho_c=T_c-s_c`$. Because the momenta are orthogonal, the energy at any time is
$`\sum_ck_c^2`$ times the number of lines that contain $`k_c`$. So the product of all exponentials is

```math
\prod_ce^{-2\nu_0k_c^2\rho_c}. \tag{7}
```

**Attachment.** The leaf of chord b is carried upwards along T nodes until a node z where it is the advecting child. Say that b is attached at z to the carried line, which contains $`k_{a(b)}`$. So b is attached at two points z', z'' of the two paths of its parent. For the root chord 1 the parent line is the backbone, that is the lines that contain p. The two attachments of chord 1 are the top node and the bottom node (the node of the external leaf). At the bottom node the
carried child is the external leaf, so the parent is 0. At the top node let i be the advecting chord and suppose $`a(i)=c\ne0`$. The external leaf is below the carried child, by the second part of the claim in Lemma 2. The two children momenta add up to p, so $`k_c`$ occurs also in the advecting child. Then c is i or a descendant of i by Lemma 2, a contradiction. So both nodes belong to the one chord with parent 0.

**Lemma 3.** Configurations with n chords at order $`p^2`$, with their times, correspond one to one to the following data: a rooted tree on chords with root chord 1, a number $`\tau\gt 0`$ (time between top and bottom node), a number $`\rho_1\gt \tau`$, and for every other chord b with parent c an unordered pair of points on the two paths of c and a number $`\rho_b`$ with
- $`\rho_b\gt |a'-a''|`$ if the points have the same side and ages a', a'',
- $`\rho_b\gt \max(a',a'')`$ if they have different sides.

The map preserves the measure. It is defined up to sets of measure zero where times coincide.

*Proof.* Let b be a chord without children, b different from 1. On the carried path from a leaf of b to z every attached chord would be a descendant of b by the claim in Lemma 2. So there is none, and the leaf of b is directly the child of z. The same holds for z''. The points z' and z'' differ, since each node has one advecting child. Remove both leaves and smooth the two nodes. The coefficients of all other $`k_c`$ in all lines are unchanged, so all other factors in (6) are unchanged, and a configuration with n-1 chords remains. Conversely, take a
configuration with n-1 chords, a chord c in it, two different points on the paths of c and a time $`s_b`$ before both of them. Attach two leaves of a new chord b there as advecting children. The other factors are unchanged, and the new factor (6) is $`\pm k_c^2`$, not zero. Exchanging the two leaves gives the same diagram, because $`k_b\to-k_b`$ is a symmetry, so the pair is unordered. The two operations are inverse to each other. Induction on n reduces to n = 1, where the diagram is unique.
If the two points are on the same path, the paths of b meet at the later point, so $`T_b=T_c-\min(a',a'')`$. If they are on different paths, the paths of b meet where the paths of c meet, so $`T_b=T_c`$. The condition that $`s_b`$ is earlier than both points is the stated one. For chord 1 the paths meet at the top node. One path runs down the backbone to the bottom node and then along the leaf, so $`\rho_1\gt \tau`$. The times are obtained from the data by a triangular linear map with determinant of modulus 1.

It remains to see that no configuration belongs to an excluded diagram. If $`K_w=0`$ for a node w below the root, all chords below w are closed there. If w is an advecting child with $`V_w\propto e_i`$, the parent a(i) occurs in a momentum outside w and in a momentum below w, which is impossible. If w is a carried child, the factor $`K_w\cdot V`$ is zero. If $`K_w=p`$ for w below the root, then one leaf of chord 1 is attached at the top node and is not below w, and the
other one is attached at the bottom node and is below w, so $`k_1`$ occurs in $`K_w`$, a contradiction. $`\square`$

**Weights.** A chord b with parent c has two nodes with factor $`(-i)^2=-1`$ and the factor (6). It gives $`-k_c^2`$ for points on the same side and $`+k_c^2`$ for points on different sides. The noise gives $`D_0k_b^{4-d-2\epsilon}`$, so with the measure one has $`u_0\nu_0^3\int_m^\infty k^{3-2\epsilon}dk`$. Define, as formal power series in $`u_0`$, $`F(\rho,k)`$ as the sum over all possible sets of descendants of a chord with momentum k and age $`\rho`$, and

```math
\varphi(\rho)=u_0\nu_0^3\int_m^\infty k^{3-2\epsilon}e^{-2\nu_0k^2\rho}F(\rho,k)dk,\qquad W(\tau)=\int_\tau^\infty\varphi(\rho)d\rho .
```

The children of a chord form a set of independent objects, so F is the exponential of the sum over one child:

```math
\ln F(\rho,k)=-k^2\Big[2\int_{0\lt a\lt a'\lt \rho}W(a'-a)da\,da'-\int_0^\rho\int_0^\rho W(\max(a,a'))da\,da'\Big].
```

Therefore $`\varphi(\rho)=\phi(D(\rho))`$ with

```math
D(\rho)=2\nu_0\rho+\int_0^\rho\int_0^\rho[W(|a-a'|)-W(\max(a,a'))]da\,da' . \tag{8}
```

The configuration sum for the response function is $`-p^2\int_0^\infty d\tau\int_\tau^\infty\varphi(\rho)d\rho`$, so

```math
\nu_T=\nu_0+\int_0^\infty W(\tau)d\tau . \tag{9}
```

**Proof of Theorem 1.** Differentiate (8): $`D'(\rho)=2\nu_0+2\int_0^\rho[W(x)-W(\rho)]dx`$. Integration by parts gives $`D'(\rho)=2\nu_0+2\int_0^\rho x\varphi(x)dx`$. So $`D''=2\rho\phi(D)`$, $`D(0)=0`$, $`D'(0)=2\nu_0`$, and $`D'(\infty)=2\nu_0+2\int_0^\infty x\varphi(x)dx=2\nu_0+2\int_0^\infty W=2\nu_T`$. *Convergence.* It remains to show that all sums and integrals above converge absolutely at each order in $`u_0`$. Fix the order N and $`\epsilon\gt 0`$. Put $`\nu_0=1`$. Every configuration has weight $`\pm`$ a positive function, and the sign is a product of the signs $`\pm k_c^2`$. So the sum of the absolute values is obtained from the same recursion with all signs positive:

```math
\varphi^+(\rho)=u_0\int_m^\infty k^{3-2\epsilon}e^{-2k^2\rho+k^2X^+(\rho)}dk,\quad X^+(\rho)=\int_0^\rho\int_0^\rho[W^+(|a-a'|)+W^+(\max(a,a'))]da\,da',\quad W^+(\tau)=\int_\tau^\infty\varphi^+(\rho)d\rho .
```

All integrands are now non-negative, so by Tonelli's theorem every order of integration and summation gives the same value, finite or not. We show that it is finite. We may assume $`\epsilon\lt 1/N`$, because $`k^{-2\epsilon}\le m^{-2(\epsilon-\epsilon')}k^{-2\epsilon'}`$ for $`k\ge m`$ and $`0\lt \epsilon'\lt \epsilon`$. Claim: for $`1\le n\le N`$ the coefficients of $`u_0^n`$ satisfy

```math
\varphi_n^+(\rho)\le C_n\rho^{-2+n\epsilon}e^{-m^2\rho},\qquad W_n^+(\tau)\le C_n'\tau^{-1+n\epsilon},\qquad X_n^+(\rho)\le C_n''\rho^{1+n\epsilon} .
```

The second bound follows from the first by integration, since $`n\epsilon\lt 1`$, and the third follows from the second, since $`n\epsilon\gt 0`$. For the first one, $`\varphi_n^+`$ is a finite sum of terms with j factors $`X^+_{n_1},\dots,X^+_{n_j}`$, $`n_1+\dots+n_j=n-1`$, times $`\frac1{j!}\int_m^\infty k^{3-2\epsilon+2j}e^{-2k^2\rho}dk`$. The last integral is at most $`e^{-m^2\rho}\int_0^\infty k^{3-2\epsilon+2j}e^{-k^2\rho}dk=C\rho^{-2+\epsilon-j}e^{-m^2\rho}`$. By induction the product of the factors $`X^+`$ is at most $`C\rho^{j+(n-1)\epsilon}`$. This gives the first bound.
Hence $`\int_0^\infty W_n^+d\tau=\int_0^\infty\rho\varphi_n^+d\rho`$ is finite for all $`n\le N`$. So the sum over configurations converges absolutely, and the rearrangements that led to (8) and (9) are justified by Fubini's theorem. The same bounds hold for $`|\varphi_n|`$, $`|W_n|`$. They show that the boundary terms $`x(W(x)-W(\rho))`$ at $`x\to0`$ and $`\rho W(\rho)`$ at $`\rho\to\infty`$ vanish (the second because $`\rho W^+_n(\rho)\le\int_\rho^\infty x\varphi_n^+dx`$), and that $`\int_0^\infty x\varphi=\int_0^\infty W`$. $`\square`$

*Remark (meaning, not used).* D is the dispersion per component, divided by 2, of two tracers that start at one point and are followed backwards in the same velocity field with independent molecular noise. W is the velocity correlation along one tracer.

## 4. Renormalisation group

Put $`a=u_0\nu_0^3\Gamma(2-\epsilon)`$. Then $`2\phi(D)=aD^{\epsilon-2}\chi(m^2D)`$ with $`\chi(x)=\Gamma(2-\epsilon,x)/\Gamma(2-\epsilon)`$. Let $`q=D'`$ and

```math
h=a\tau^2D^{\epsilon-2}/q,\qquad \rho=\tau q/D .
```

Since D is increasing (as a formal series with leading term $`2\nu_0\tau`$) one can use $`y=\ln(m^2D)`$ as independent variable. From $`D''=a\tau D^{\epsilon-2}\chi`$ one gets $`d\ln\tau/dy=1/\rho`$, $`d\ln q/dy=\chi h/\rho`$ and

```math
\frac{dh}{dy}=h\Big(\frac2\rho+\epsilon-2-\frac{\chi h}\rho\Big),\qquad \frac{d\rho}{dy}=1+\chi h-\rho . \tag{10}
```

The definitions give the identity

```math
q^3=a\rho^2D^\epsilon/h . \tag{11}
```

**4.1 No cutoff.** Let $`\chi=1`$. The perturbative solution has $`h=z+O(z^2)`$ and $`\rho=1+O(z)`$ as formal series in $`z=aD^\epsilon/(8\nu_0^3)`$. So $`\rho=R(h)`$ with a formal series $`R=1+\sum r_n(\epsilon)h^n`$. Set $`B(h)=h(2+(\epsilon-2)R(h)-h)`$. Multiplying (10) by $`\rho`$ shows

```math
R'(h)B(h)=R(h)(1+h-R(h)). \tag{12}
```

At order n this reads $`(1+n\epsilon)r_n=`$ polynomial in $`r_1,\dots,r_{n-1}`$ and $`\epsilon`$. So $`r_n`$ is unique and analytic for $`|\epsilon|\lt 1/n`$. Moreover $`r_1=1/(1+\epsilon)`$ and $`B(h)=\epsilon h-\big(1+(2-\epsilon)r_1\big)h^2+\dots`$, where the coefficient of $`h^2`$ is -3 at $`\epsilon=0`$. Denote by $`\eta(y)`$ this solution h. It obeys $`d\eta/dy=b(\eta)`$ with $`b=B/R`$. Let $`\eta_1=\eta(0)`$ be its value at $`D=m^{-2}`$. At fixed $`u_0`$, $`\nu_0`$ the number $`\eta_1`$ depends on m only through $`z=am^{-2\epsilon}/(8\nu_0^3)`$, so

```math
m\partial_m\eta_1=-2b(\eta_1). \tag{13}
```

**4.2 With cutoff.** *Lemma 4.* The coupling u of Section 0 at $`\mu=m`$ is $`u=\Phi(\eta_1)=\frac8{\Gamma(2-\epsilon)}\eta_1(1+\sum_{n\ge1}\varphi_n(\epsilon)\eta_1^n)`$ with $`\varphi_n`$ analytic near $`\epsilon=0`$.

*Proof.* Every statement is at a fixed order n in $`\eta_1`$ and for $`|\epsilon|\lt \epsilon_n`$ with $`\epsilon_n`$ small. The flow $`d\eta/dy=b(\eta)`$ gives $`\eta(y)=\sum e_n(y,\epsilon)\eta_1^n`$ with $`e_1=e^{\epsilon y}`$. The $`e_n`$ are obtained by integrating from y = 0, so they are analytic in $`\epsilon`$ and bounded by $`C(1+|y|)^ne^{n|\epsilon||y|}`$. Look for a solution of (10) of the form $`h=\eta+\alpha`$, $`\rho=R(\eta)+\kappa`$, with series
$`\alpha=\sum\alpha_n\eta_1^n`$ and $`\kappa=\sum\kappa_n\eta_1^n`$ that vanish for $`y\to-\infty`$. Write $`\bar\chi=1-\chi(e^y)`$. It is analytic in $`\epsilon`$ and $`O(e^{(2-|\epsilon|)y})`$ for $`y\to-\infty`$. Order n of (10) is

```math
\alpha_n'=\epsilon\alpha_n+A_n,\qquad \kappa_n'=-\kappa_n+\alpha_n+C_n ,
```

where $`A_n`$, $`C_n`$ are polynomials in the coefficients of lower order of $`\eta,\alpha,\kappa`$ (for $`C_n`$ also $`e_n`$) and $`\bar\chi`$, and every term has a factor $`\bar\chi`$, $`\alpha_j`$ or $`\kappa_j`$ with $`j\lt n`$. By induction all are $`O(e^y)`$ for $`y\to-\infty`$ and grow at most like a power of y times $`e^{C|\epsilon|y}`$ for $`y\to+\infty`$. The solutions that vanish at $`-\infty`$ are
$`\alpha_n=\int_{-\infty}^ye^{\epsilon(y-y')}A_ndy'`$ and $`\kappa_n=\int_{-\infty}^ye^{-(y-y')}(\alpha_n+C_n)dy'`$. They are analytic in $`\epsilon`$.

This is the solution of Theorem 1. For $`0\lt \epsilon\lt \epsilon_n`$ define q by (11) and $`\tau=\rho D/q`$. Then (10) gives $`d\ln q/dy=\frac13(2\rho'/\rho+\epsilon-h'/h)=\chi h/\rho`$ and $`d\ln\tau/dy=\rho'/\rho+1-\chi h/\rho=1/\rho`$, which is the equation $`D''=2\tau\phi(D)`$. For $`D\to0`$ the ratios $`h/\eta`$ and $`\rho/R(\eta)`$ tend to 1 at each order, so q has the same limit as in the case without cutoff, which is $`2\nu_0`$, and $`\tau\to0`$.
The formal solution with these initial data is unique, because order n is a linear equation $`D_n''=`$ known with $`D_n(0)=D_n'(0)=0`$.

Now $`\ln q(\infty)-\ln q(0)=\int_0^\infty\chi h\rho^{-1}dy=:I`$, where q(0) is the value at y = 0. The function $`\chi(e^y)`$ decays like $`e^{-e^y}`$ times a power of $`e^y`$, so I is a series in $`\eta_1`$ without constant term and with coefficients analytic in $`\epsilon`$. By Theorem 1 $`\nu_T=q(\infty)/2`$. With (11) at y = 0, that is $`am^{-2\epsilon}=q(0)^3h(0)/\rho(0)^2`$,

```math
u=\frac{u_0\nu_0^3m^{-2\epsilon}}{\nu_T^3}=\frac{8am^{-2\epsilon}}{\Gamma(2-\epsilon)q(\infty)^3}=\frac8{\Gamma(2-\epsilon)}\frac{h(0)}{\rho(0)^2}e^{-3I} .
```

Here $`h(0)=\eta_1+O(\eta_1^2)`$ and $`\rho(0)=1+O(\eta_1)`$ with analytic coefficients. $`\square`$

**4.3 Beta function and exponent.** By (13) and Lemma 4, $`\beta(u)=-2\Phi'(\eta)b(\eta)`$ at $`\eta=\Phi^{-1}(u)`$. Its coefficients are analytic near $`\epsilon=0`$, and $`\beta=-2\epsilon u+\frac34u^2(1+O(\epsilon))+\dots`$ (this is $`\gamma_1=1/4`$). The series $`b(\eta)/\eta=\epsilon+(-3+O(\epsilon))\eta+\dots`$ has exactly one zero $`\eta^*(\epsilon)`$ that is a formal series with $`\eta^*(0)=0`$. So $`u^*=\Phi(\eta^*)`$ is the unique non-trivial zero of $`\beta`$ that vanishes at $`\epsilon=0`$. Since
$`b(\eta^*)=0`$, the chain rule gives $`\beta'(u^*)=-2b'(\eta^*)`$. The factor $`\Phi'`$ cancels, and the same computation shows that a further change $`u'=u(1+\sum c_nu^n)`$ with regular $`c_n`$ does not change $`\omega`$.

Write $`R^*=R(\eta^*)`$. From $`B(\eta^*)=0`$ and (12), and since $`R^*=1+O(\epsilon)`$ is not zero, $`R^*=1+\eta^*`$. The zero of the bracket in B is $`2+(\epsilon-2)(1+\eta^*)-\eta^*=0`$. So

```math
\eta^*=\frac\epsilon{3-\epsilon},\qquad R^*=\frac3{3-\epsilon} .
```

Let $`\lambda=B'(\eta^*)`$ and $`R'=R'(\eta^*)`$. Differentiate (12) at $`\eta^*`$: $`R'\lambda=R^*(1-R')`$, so $`R'=R^*/(\lambda+R^*)`$. Here $`\lambda+R^*`$ is invertible because $`\lambda(0)=0`$. Differentiate B: $`\lambda=\eta^*((\epsilon-2)R'-1)`$. Eliminate R':

```math
\lambda^2+(R^*+\eta^*)\lambda+(3-\epsilon)\eta^*R^*=0,\qquad\text{that is}\qquad \lambda^2+\frac{3+\epsilon}{3-\epsilon}\lambda+\frac{3\epsilon}{3-\epsilon}=0 .
```

Since $`b'(\eta^*)=\lambda/R^*`$, we have $`\omega=-2\lambda/R^*=-\frac23(3-\epsilon)\lambda`$. Insert $`\lambda=-3\omega/(2(3-\epsilon))`$ and multiply by $`\frac43(3-\epsilon)^2`$:

```math
3\omega^2-2(3+\epsilon)\omega+4\epsilon(3-\epsilon)=0 .
```

The root with $`\omega(0)=0`$ is the one in Theorem 2, because $`(3+\epsilon)^2-12\epsilon(3-\epsilon)=9-30\epsilon+13\epsilon^2`$. $`\square`$

## 5. Remarks

1. The convergence radius of the series is $`(15-6\sqrt3)/13`$, about 0.3544, the smaller zero of $`9-30\epsilon+13\epsilon^2`$. The singularity is a square root branch point, not a pole. The conjectured fraction has its first pole at $`3(5-\sqrt3)/22`$, about 0.4456.
2. *Other schemes.* Theorem 2 is proved for the scheme of Section 0 and for all couplings $`u'=u(1+\sum c_nu^n)`$ with regular $`c_n`$. The transfer to another renormalisation scheme, for example that of arXiv 2610.01507 (normalisation at external momentum $`\mu`$, m = 0), uses one standard fact that is not proved here: the model is multiplicatively renormalisable, with counterterms that do not depend on the infrared cutoff m. Given this fact the argument is short. Let $`u'=u_0\nu_0^3\mu^{-2\epsilon}/\nu'^3`$ be the coupling and $`\nu'`$ the viscosity of the other scheme. The ratio $`\nu_T/\nu'`$ at $`m=\mu`$ is a renormalised quantity, so it is
a series $`1+\sum d_n(\epsilon)u'^n`$ with $`d_n`$ regular at $`\epsilon=0`$. By definition $`u=u'(\nu'/\nu_T)^3`$, so u and u' are related by a regular change, and $`\omega`$ is the same.
3. The equation $`D''=2\tau\phi(D)`$ also gives the scheme dependent $`\gamma_\nu`$. The four-loop result of arXiv 2406.14575, eq. (42) to (44), is reproduced (claim 4 of `verify.py`, high precision numerics, not part of the proof).
4. Not claimed: uniformity of the limit $`d\to\infty`$ at $`\epsilon=0`$ for the renormalised coefficients (the opposite order of the two expansions), corrections in 1/d, convergence of perturbation theory, and anything at $`\epsilon=2`$.
