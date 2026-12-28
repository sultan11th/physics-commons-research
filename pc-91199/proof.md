# No finite network of the three conductors attains the maximal rectification ratio

## 1. Statement

**Setting.** A design is a finite connected graph with distinct terminals $`H,D`$. Each rod has a factor $`g\gt 0`$ and a material $`a\in\{A,B,C\}`$ with the conductivities
$`A=(1,1,1)`$, $`B=(1,64,1)`$, $`C=(1,64,64)`$ on the temperature bands with endpoints $`0,16/21,17/21,1`$. State $`+`$ has terminal temperatures $`(1,0)`$ at $`(H,D)`$ and state $`-`$ has $`(0,1)`$.
$`I_+,I_-`$ are the currents out of the hot terminal. $`R_m`$ is the supremum of $`I_+/I_-`$ over designs with at most $`m`$ rods, and $`R_*=\sup_m R_m`$.

**Theorem.** No finite design has $`I_+/I_-=R_*`$. Consequently $`R_m\lt R_*`$ for every $`m\ge1`$, so the answer to the question "Is there a finite $`m\ge1`$ for which $`R_m=\sup_n R_n`$?" is no. Every finite design is strictly beaten by another finite design.

**Plan of the proof.** Suppose a finite optimizer exists. Lemmas 3 to 5 change it into another optimizer with few kinds of junctions. Lemma 6 shows that a dual potential takes equal values at both ends of every rod at a junction strictly inside a cell. So such a junction is not joined to a terminal (Lemma 7). Networks with this property have ratio at most $`9/2`$ (Lemma 8, exact certificate). But $`R_*\gt 9/2`$ (explicit design). This is a contradiction.

**What a reader has to check.** The program `verify.py` checks the two numerical inputs of the theorem completely (the finite tests of Lemma 8 and the design of section 7). It tests Lemmas 3 to 6 only on random instances and through their matrix algebra. The theorem rests on the written proofs of Lemmas 1 to 9. The new arguments are in sections 4 to 6.

**What is known.** The dual criterion, the tightness of rods and the choice of a strict dual potential (Lemma 2) are from the note of the proposers, Zhang and Cui (sections 5 to 8). The attainment of each $`R_m`$ (Lemma 9) is their section 3. We prove both again so that this text is complete. The corner test for quadratic potentials was suggested in the review of public issue 8500. The closest public result on the question itself is issue 11442, compared in section 10. It has a rigidity statement for junctions at which the dual potential is differentiable. New here are the removal of junctions (Lemmas 3 to 5), the unconditional form of the rigidity lemma (Lemma 6, no differentiability is assumed), the certificate of Lemma 8, the 31-rod design and the theorem.

## 2. Coordinates and balanced configurations

Stretch temperature by the piecewise linear map that sends $`0,16/21,17/21,1`$ to $`0,1,2,3`$. A junction with temperatures $`\theta_+,\theta_-`$ in the two states becomes a point $`X=(u,v)`$ of the square $`Q=[0,3]^2`$. The terminals are $`H=(3,0)`$ and $`D=(0,3)`$.

Let $`L_a`$ be the piecewise linear function on $`[0,3]`$ with $`L_a(0)=0`$ and slopes

| material | on [0,1] | on [1,2] | on [2,3] | factor $`\kappa_a`$ |
|---|---|---|---|---|
| A | 16 | 1 | 4 | 1 |
| B | 4 | 16 | 1 | 4 |
| C | 1 | 4 | 16 | 16 |

The band lengths are $`16/21,1/21,4/21`$. So 21 times the integral of the conductivity of $`a`$ is $`\kappa_aL_a`$. We absorb $`\kappa_a/21`$ in the factor $`g`$. This changes no current. Put $`U_a(X)=(L_a(u),L_a(v))`$. Each $`L_a`$ is strictly increasing, so $`U_a`$ is a homeomorphism of $`Q`$ onto a square.

A rod $`(X,Y,a,g)`$ has the flux vector $`g(U_a(X)-U_a(Y))`$ out of $`X`$. Its components are the currents in the states $`+`$ and $`-`$.

**Definition.** A *balanced configuration* is a finite nonempty list of rods $`(X,Y,a,g)`$ with $`X\ne Y`$ in $`Q`$ and $`g\gt 0`$, such that at each point other than $`H,D`$ the flux vectors out of that point sum to zero. Its vertices are the endpoints of its rods. Vertices other than $`H,D`$ are called *free*.

**Lemma 1.** (a) Each design has exactly one steady state for each choice of terminal temperatures. It gives a balanced configuration with the same net fluxes at $`H`$ and $`D`$. Conversely, a balanced configuration is a design with these currents.
(b) In a balanced configuration every connected component contains $`H`$ and $`D`$. So the graph is connected.
(c) Every free vertex can be joined to $`H`$ by a path avoiding $`D`$, and to $`D`$ by a path avoiding $`H`$.
(d) Every free vertex lies in the open square $`(0,3)^2`$.
(e) $`I_+\gt 0`$, $`I_-\gt 0`$ and $`1/64\le I_+/I_-\le64`$. The flux vector of each rod has components of modulus at most $`I_+`$ and $`I_-`$.

*Proof.* (b) Let $`\mathcal K`$ be a set of rods that is connected and balanced at all of its vertices except possibly $`H,D`$. Suppose it does not contain $`H`$. Let $`m`$ be the maximum of $`u`$ on its vertices. If $`m\gt 0`$, then the vertices with $`u=m`$ are free, since $`u(D)=0`$. The net flux at such a vertex is a sum of nonnegative terms $`g(L_a(m)-L_a(u'))`$, so all neighbours have $`u'=m`$. By connectedness $`u=m`$ on $`\mathcal K`$. If $`m=0`$, then $`u=0`$ on $`\mathcal K`$. So $`u`$ is constant. Let $`m'`$ be the minimum of $`v`$. If $`m'\lt 3`$, the vertices with $`v=m'`$ are free, since $`v(D)=3`$, and the same argument shows that $`v`$ is constant. If $`m'=3`$, then $`v`$ is constant as well. So all vertices of $`\mathcal K`$ coincide. This contradicts $`X\neq Y`$ for a rod. By symmetry $`\mathcal K`$ contains $`D`$ as well.

(c) Let $`p`$ be free, let $`K'`$ be the component of $`p`$ after deletion of the vertex $`D`$, and take all rods with an endpoint in $`K'`$. This list is connected and balanced at each of its vertices except possibly $`H`$ and $`D`$. By (b) it contains $`H`$, so $`H\in K'`$. The other claim is symmetric.

(d) Let $`p`$ be free with $`u(p)=3`$. As in (b), all neighbours of $`p`$ have $`u=3`$, and this passes on through free vertices. By (c) there is a path from $`p`$ to $`D`$ through free vertices. So $`u(D)=3`$, which is false. If $`u(p)=0`$, use the minimum and a path to $`H`$. The coordinate $`v`$ is treated in the same way.

(a) *Existence.* Take the design in one state, and start with temperature 0 at all free junctions. Visit the free junctions cyclically and replace the temperature of the visited one by the value that balances it. The net current out of a junction is continuous and strictly increasing in its own temperature and decreasing in those of its neighbours. It is at most zero at its own temperature 0 and at least zero at its own temperature 1. So this value exists, is unique, and is a monotone function of the neighbours. By induction all temperatures increase and stay at most 1. The limit is a steady state by continuity. *Uniqueness.* Let $`\theta,\theta'`$ be two steady states and let $`P`$ be the set of junctions with $`\theta\gt \theta'`$. If $`P`$ is not empty, it contains no terminal, and by connectedness some rod leaves $`P`$. Each rod leaving $`P`$ carries strictly more current out of $`P`$ in $`\theta`$ than in $`\theta'`$. But both total currents out of $`P`$ are zero. So $`P`$ is empty, and by symmetry $`\theta=\theta'`$. *Correspondence.* Send every junction to its point of $`Q`$. Junctions at equal points are merged. Rods between equal points carry no flux and are deleted. Balances add up under merging. A free junction may land on $`H`$ or $`D`$. It was balanced, so the net flux at that terminal does not change. The list is not empty, since the terminals are connected and lie at different points. Conversely, a balanced configuration is a finite graph, connected and containing $`H,D`$ by (b), and its two coordinates are steady states.

(e) Replace each rod in state $`+`$ by a linear rod with conductance $`g`$ times the mean physical conductivity between its end temperatures. This mean lies in $`[1,64]`$. The linear network has the same steady state. If $`\Gamma`$ is the conductance between $`H`$ and $`D`$ of the linear network with conductances $`g`$ (physical factors), then monotonicity of the conductance in the rod conductances gives $`\Gamma\le I_+\le64\Gamma`$. In the same way $`\Gamma\le I_-\le64\Gamma`$. Moreover $`\Gamma\gt 0`$ by connectedness. In each state current runs from higher to lower temperature, so the flow has no cycles and is a sum of flows along paths from the hot to the cold terminal. So no rod carries more than the total. $`\square`$

By (e), $`R_*\le64`$ is finite. By (a) we can work with balanced configurations. The *ratio* of a configuration is $`I_+/I_-`$, where the net flux out of $`H`$ is $`(I_+,-I_-)`$. An *optimizer* is a balanced configuration with ratio $`R_*`$.

**Lemma 9.** Each $`R_m`$ is attained by a design with at most $`m`$ rods.

*Proof.* Take configurations with at most $`m`$ rods and ratios tending to $`R_m`$. Scale all $`g`$ so that $`I_-=1`$. After passing to a subsequence, the graph, the materials and the number of rods are fixed, the positions of the vertices converge in $`Q`$, and the flux vectors converge, since they are bounded by (e). Let a rod have limit ends $`X,Y`$ and limit flux $`J`$. If $`X\ne Y`$, then $`U_a(X)-U_a(Y)\ne0`$, so its factor $`g`$ converges to a finite limit $`g_0\ge0`$ and $`J=g_0(U_a(X)-U_a(Y))`$. Keep the rod if $`g_0\gt 0`$ and delete it if $`g_0=0`$ (then $`J=0`$). If $`X=Y`$, delete the rod. Its fluxes at its two ends cancel at the common limit point. So the sum of the limit fluxes out of each point other than $`H,D`$ is zero. The net flux at the point $`H`$ is the limit of the net fluxes at $`H`$, because free vertices that tend to $`H`$ are balanced. So it equals $`(R_m,-1)`$. The list is not empty since this is not zero. It is a balanced configuration with at most $`m`$ rods and ratio $`R_m`$. $`\square`$

So if $`R_m=R_*`$ for some $`m`$, then an optimizer exists. It remains to show that there is none.

## 3. The dual potential

Write $`s=R_*`$.

**Lemma 2.** (a) There is a function $`Z=(F,G)`$ on $`Q`$ with $`Z(H)=(1,s)`$, $`Z(D)=(0,0)`$, $`0\le F\le1`$, $`0\le G\le s`$ and

```math
(U_a(X)-U_a(Y))\cdot(Z(X)-Z(Y))\le0\quad\text{for all materials }a\text{ and all }X,Y\in Q.\tag{1}
```

No regularity of $`Z`$ is claimed. We call such $`Z`$ *feasible*. (The proof uses Tychonoff's theorem for a product over all points of $`Q`$, and so a form of the axiom of choice, as in the proposers' note.)
(b) If $`\mathcal N`$ is an optimizer, then for every feasible $`Z`$ equality holds in (1) for each rod of $`\mathcal N`$.
(c) If $`\mathcal N`$ is an optimizer, there is a feasible $`Z`$ with $`0\lt F\lt 1`$ and $`0\lt G\lt s`$ at all free vertices of $`\mathcal N`$.

*Proof.* **A bound for imperfect balance.** Take a finite graph with rods of the three materials, containing $`H,D`$, not necessarily connected, in one state. Let $`\theta`$ be a steady state (constant on components with at most one terminal). Let $`t`$ be any trial temperatures with the right terminal values, let $`b_i`$ be the trial net current out of junction $`i`$, and let $`B_H`$ be the true net current out of $`H`$. We claim

```math
b_H+\sum_{i\text{ free}}\min(b_i,0)\le B_H.\tag{2}
```

Let $`P`$ be the set of free junctions with $`t_i\lt \theta_i`$. The true net currents at $`P`$ are zero, so $`\sum_{i\in P}b_i`$ is the sum, over the rods from $`P`$ to its complement, of the change (trial minus true) of the current out of $`P`$. Each change is strictly negative, because the end in $`P`$ is colder in the trial and the other end is not. So the changes on the rods from $`P`$ to $`H`$ sum to at least $`\sum_{i\in P}b_i`$. Seen from $`H`$, the current toward $`P`$ changes by at most $`-\sum_{i\in P}b_i`$. Toward junctions with $`t_i\ge\theta_i`$ the current out of $`H`$ does not increase. Hence $`b_H-B_H\le-\sum_{i\in P}b_i\le-\sum_{i\text{ free}}\min(b_i,0)`$. This is (2).

(a) Take a finite set $`E\subset Q`$ that contains $`H,D`$. Consider the vector of the left sides of (1) for all pairs of $`E`$ and all $`a`$, where the values $`Z(X)`$, $`X\in E\setminus\{H,D\}`$, range over the box $`[0,1]\times[0,s]`$. These vectors form a compact convex set $`V`$. Suppose that $`V`$ does not meet the closed orthant of vectors with no positive component. Strict separation gives weights $`g`$ with $`\inf_V g\cdot y\gt \sup g\cdot y'`$, where $`y'`$ runs over the orthant. The supremum is finite, so all $`g\ge0`$, and then it is zero. Use the $`g`$ as rod factors on the graph with vertex set $`E`$, dropping zeros. The trial temperatures are the coordinates of the points. Let $`b^+(X),b^-(X)`$ be the trial net currents out of $`X`$. Summation over rods, grouped by vertices, gives

```math
\sum_{\text{rods}}g(U_a(X)-U_a(Y))\cdot(Z(X)-Z(Y))=b^+(H)+s\,b^-(H)+\sum_{X\text{ free}}\big(b^+(X)F(X)+b^-(X)G(X)\big).
```

Its minimum over the boxes is $`b^+(H)+\sum\min(b^+(X),0)+s\,(b^-(H)+\sum\min(b^-(X),0))`$. By (2) in both states this is at most $`B_H^++sB_H^-`$. If $`H`$ and $`D`$ are connected in the graph, their component is a design with $`B_H^+=I_+`$ and $`B_H^-=-I_-`$, and $`I_+-sI_-\le0`$. If they are not connected, both terms are zero. So the minimum is at most zero. This contradicts strict separation. Hence (1) can be satisfied on every finite $`E`$. For fixed $`a,X,Y`$, (1) defines a closed subset of the product of the boxes over all points of $`Q`$ (with the two terminal values fixed). This product is compact by Tychonoff's theorem. Finitely many of these closed sets always have a common point. So all of them have a common point.

(b) The same summation for a balanced configuration gives

```math
\sum_{\text{rods}}g(U_a(X)-U_a(Y))\cdot(Z(X)-Z(Y))=I_+-sI_-.\tag{3}
```

For an optimizer this is zero. All terms are at most zero, so all are zero.

(c) We show first: for each free vertex $`X`$ there is a feasible $`Z`$ with $`F(X)\gt 0`$. Suppose that $`F(X)=0`$ for every feasible $`Z`$. Fix a feasible $`Z`$ and let $`Y=X-\epsilon e_1`$ with small $`\epsilon\gt 0`$. This is possible by Lemma 1(d). Every limit point of $`Z(Y)`$ as $`\epsilon\to0`$ may replace $`Z(X)`$: take the limit in (1) between $`Y`$ and each other fixed point. So $`F(Y)\to0`$. Let $`(X,X_j,a_j,g_j)`$ be the rods at $`X`$, and let $`L_{a_j}(X_1)-L_{a_j}(X_1-\epsilon)=\epsilon p_j`$. Then $`1\le p_j\le16`$. Sum (1) for the pairs $`Y,X_j`$ in material $`a_j`$ with weights $`g_j`$. The part with $`U_{a_j}(X)-U_{a_j}(X_j)`$ is

```math
\sum_jg_j(U_{a_j}(X)-U_{a_j}(X_j))\cdot(Z(Y)-Z(X_j))=0,
```

since $`Z(Y)`$ meets the balance at $`X`$, and by (b) the vector $`Z(X_j)`$ may be replaced by $`Z(X)`$, which meets the balance too. What remains is $`-\epsilon\sum_jg_jp_j(F(Y)-F(X_j))\le0`$. So $`F(Y)`$ is at least the mean of the $`F(X_j)`$ with weights $`g_jp_j`$. Let $`\epsilon\to0`$. The weights stay between positive bounds and $`F\geq0`$, so $`F(X_j)=0`$ for all $`j`$. This holds for every feasible $`Z`$. So the property passes to all neighbours. By Lemma 1(c) it reaches a neighbour of $`H`$ through free vertices, and then $`F(H)=0`$. This is false.

In the same way $`Y=X+\epsilon e_1`$ excludes that $`F(X)=1`$ for all feasible $`Z`$. The inequality is then that $`F(Y)`$ is at most the weighted mean, and the property passes to $`D`$, where $`F=0`$. The same argument in the second coordinate excludes that $`G(X)=0`$ always (it passes to $`H`$, where $`G=s\gt 0`$) and that $`G(X)=s`$ always (it passes to $`D`$, where $`G=0`$). So for each of the finitely many free vertices and each of the four strict inequalities there is a feasible $`Z`$ that satisfies it. Feasibility is a convex condition. The average of these finitely many functions satisfies all strict inequalities. $`\square`$

## 4. Reduction of junctions

A *closed cell* is $`[i,i+1]\times[j,j+1]`$ with $`i,j\in\{0,1,2\}`$. On it $`U_a`$ is affine with linear part $`K_a=\mathrm{diag}(p_a,q_a)`$, where $`p_a`$ is the slope of $`L_a`$ on $`[i,i+1]`$ and $`q_a`$ its slope on $`[j,j+1]`$. Two materials are in the same *class* in a cell if their matrices $`K_a`$ are proportional, that is, if the ratios $`p_a/q_a`$ are equal. For $`i=j`$ all ratios are 1. For $`i\ne j`$ the ratios are

| cell | A | B | C |
|---|---|---|---|
| [0,1]x[1,2] | 16 | 1/4 | 1/4 |
| [0,1]x[2,3] | 4 | 4 | 1/16 |
| [1,2]x[2,3] | 1/4 | 16 | 1/4 |

and the mirror cells have the inverse ratios. So there is one class in a diagonal cell and there are exactly two in an off-diagonal cell.

**Subdivision.** Let $`(X,Y,a,g)`$ be a rod. Along it, $`U_a`$ runs linearly from $`U_a(X)`$ to $`U_a(Y)`$. Cut it at the finitely many interior points where $`u`$ or $`v`$ crosses 1 or 2. A piece that covers the fraction $`t`$ gets the factor $`g/t`$. All pieces carry the flux of the rod. So the result is balanced with the same net fluxes at $`H,D`$. A cut point lies in $`(0,3)^2`$, because it is strictly between $`X`$ and $`Y`$ in both coordinates or shares a coordinate with both, and by Lemma 1(d) the vertices $`X,Y`$ never share a coordinate 0 or 3. (The points $`H`$ and $`D`$ share none, and a free vertex has none.) So cut points are not terminals. After subdivision each rod lies in one closed cell, in the sense that both ends do. A cut point may coincide with another vertex. This does no harm.

From now on each rod has both ends in a common closed cell. An *open-cell junction* is a free vertex $`p`$ in the interior of a cell. All its neighbours $`q_i`$ lie in the closed cell. Its rods have fluxes $`n_i'=g_iK_i(p-q_i)`$ with $`K_i=K_{a_i}`$, and $`\sum_in_i'=0`$. The rods at $`p`$ form its *star*.

**Lemma 3 (one class).** Suppose that all rods at $`p`$ are of one class, or more generally that some of the rods at $`p`$ are of one class and their fluxes sum to zero. Then these rods can be replaced by rods between their outer ends $`q_i`$, inside the same closed cell, without changing the net flux at any $`q_i`$.

*Proof.* Let $`K_i=c_iK`$ and $`w_i=g_ic_i`$, $`W=\sum w_i`$. The balance gives $`p=\sum_i(w_i/W)q_i`$. For $`i\lt j`$ put a rod between $`q_i`$ and $`q_j`$ of material $`a_1`$ with factor $`w_iw_j/(Wc_1)`$. If $`q_i=q_j`$, omit it. The new flux out of $`q_i`$ is $`\sum_j(w_iw_j/W)K(q_i-q_j)=w_iK(q_i-p)`$, which is the old one. $`\square`$

**Lemma 4 (parallel fluxes).** Let $`p`$ be an open-cell junction whose fluxes are all multiples of one vector $`n\ne0`$. Then its star can be replaced by rods between its neighbours, inside the closed cell, without changing the net flux at any neighbour.

*Proof.* *Case 1: $`n`$ has a zero component*, say $`n_2=0`$. Then all $`q_i`$ have the second coordinate of $`p`$. The fluxes are $`g_ip_{a_i}(u(p)-u(q_i))`$ in the first component and 0 in the second. Repeat the proof of Lemma 3 with $`w_i=g_ip_{a_i}`$, $`K`$ replaced by the scalar 1, and new factors $`w_iw_j/(Wp_{a_1})`$. The second components of all new fluxes are zero, since the $`q_i`$ share this coordinate. The case $`n_1=0`$ is the same.

*Case 2: both components of $`n`$ are nonzero.* Write $`n_i'=c_in`$ with $`c_i\ne0`$ and $`\sum c_i=0`$. Choose numbers $`t_{ij}\ge0`$ for $`c_i\gt 0\gt c_j`$ with $`\sum_jt_{ij}=c_i`$ and $`\sum_it_{ij}=-c_j`$. Split rod $`i`$ into parallel rods with factors $`g_it_{ij}/|c_i|`$, and rod $`j`$ into parallel rods with factors $`g_jt_{ij}/|c_j|`$. For each pair with $`t_{ij}\gt 0`$ we get a path $`q_j\to p\to q_i`$ of two rods that carries the flux $`n'=t_{ij}n`$. Let its materials be $`a`$ (from $`q_j`$) and $`b`$ (to $`q_i`$), with factors $`1/x`$ and $`1/y`$. With $`d=q_j-q_i`$ we have

```math
d=(xK_a^{-1}+yK_b^{-1})n',\qquad x,y\gt 0.
```

So $`d_1`$ has the sign of $`n_1'`$ and $`d_2`$ the sign of $`n_2'`$, and both are nonzero. If $`a,b`$ are of one class, then $`n'`$ is a positive multiple of $`K_ad`$. Replace the path by one rod $`q_jq_i`$ of material $`a`$ with this multiple as its factor. If the classes differ, then

```math
\frac{n_2'}{n_1'}=\frac{d_2}{d_1}\cdot\frac{x/p_a+y/p_b}{x/q_a+y/q_b}.
```

The last fraction is the mean of $`q_a/p_a`$ and $`q_b/p_b`$ with the positive weights $`x/q_a`$ and $`y/q_b`$. So it lies strictly between these two different numbers. The vectors $`K_ad`$, $`K_bd`$ and $`n'`$ lie in one open quadrant, and the slope of $`n'`$ is strictly between those of $`K_ad`$ and $`K_bd`$. So $`n'=\alpha K_ad+\beta K_bd`$ with $`\alpha,\beta\gt 0`$. Replace the path by two parallel rods $`q_jq_i`$ of materials $`a,b`$ with factors $`\alpha,\beta`$. In each case the flux out of $`q_j`$ and into $`q_i`$ is unchanged. $`\square`$

**Lemma 5.** Let $`\mathcal N`$ be an optimizer. Then there is an optimizer $`\mathcal N'`$ such that each rod has both ends in one closed cell, and such that each open-cell junction $`p`$ of $`\mathcal N'`$ has the following properties: it lies in an off-diagonal cell, its rods are of two classes, its fluxes span the plane, and one of the two classes contains two rods at $`p`$ with nonparallel fluxes.

*Proof.* Subdivide. Then remove open-cell junctions as long as one of these cases occurs. (i) All rods at $`p`$ are of one class: Lemma 3. This includes all junctions in diagonal cells. (ii) All fluxes at $`p`$ are parallel: Lemma 4. (iii) There are two classes, the fluxes of the first are all parallel to $`n_1`$, those of the second all parallel to $`n_2`$, and $`n_1,n_2`$ are independent. Then the fluxes of each class sum to zero separately, since the total is zero. Apply Lemma 3 to each class. Each removal gives rods in the same closed cell, creates no new vertex, removes $`p`$, and keeps the balance at all other vertices and the net fluxes at $`H,D`$. So the number of open-cell junctions falls and the procedure ends. The ratio stays $`R_*`$, and the list is not empty since the net flux at $`H`$ is not zero. Let $`p`$ be an open-cell junction that is left. By (i) its rods are of two classes, so its cell is off-diagonal. By (ii) its fluxes span the plane. If the fluxes of each class were all parallel, then the two directions would be parallel (case ii) or independent (case iii). So one class has two nonparallel fluxes. $`\square`$

## 5. Rigidity

**Lemma 6.** Let $`\mathcal N'`$ be as in Lemma 5, $`Z`$ feasible, and $`p`$ an open-cell junction of $`\mathcal N'`$. Then $`Z(q)=Z(p)`$ for each neighbour $`q`$ of $`p`$.

*Proof.* Put $`T=-Z`$. Let the rods at $`p`$ go to $`q_i`$ with factor $`g_i`$ and matrix $`K_i`$. Put $`n_i=K_i(p-q_i)\ne0`$ and $`w_i=T(p)-T(q_i)`$. Then $`\sum g_in_i=0`$, and $`n_i\cdot w_i=0`$ by Lemma 2(b). For small $`d`$ let $`\tau(d)=T(p+d)-T(p)`$. The function $`\tau`$ is bounded.

*Step 1: $`\tau(d)=O(|d|)`$.* For small $`d`$ the point $`p+d`$ is in the open cell. By (1) for $`p+d`$ and $`q_i`$ in material $`a_i`$,

```math
(n_i+K_id)\cdot(w_i+\tau(d))\ge0,\quad\text{so}\quad n_i\cdot\tau(d)\ge-w_i\cdot K_id-K_id\cdot\tau(d).\tag{4}
```

The right side is at least $`-C|d|`$. The $`n_i`$ span the plane and $`\sum g_in_i=0`$ with all $`g_i\gt 0`$, so each unit vector $`e`$ is a combination of the $`n_i`$ with nonnegative coefficients bounded by a constant. (Write $`e=\sum x_in_i`$ with bounded $`x_i`$ and add a multiple of $`\sum g_in_i=0`$.) So $`e\cdot\tau(d)\ge-C'|d|`$ for all unit vectors $`e`$. Take $`e=-\tau(d)/|\tau(d)|`$ to get $`|\tau(d)|\le C'|d|`$.

*Step 2: $`\tau`$ is linear up to second order.* Now (4) gives $`n_i\cdot\tau(d)=-w_i\cdot K_id+r_i(d)`$ with $`r_i(d)\ge-C|d|^2`$. Multiply by $`g_i`$ and sum: $`0=-d\cdot\sum_ig_iK_iw_i+\sum_ig_ir_i(d)`$. So $`d\cdot\sum g_iK_iw_i\ge-C|d|^2`$ for all small $`d`$. Use $`d`$ and $`-d`$ and let $`|d|\to0`$ to get $`\sum g_iK_iw_i=0`$. Then $`\sum g_ir_i(d)=0`$, and with the lower bounds this gives $`|r_i(d)|\le C|d|^2`$. Two of the $`n_i`$ are independent. So there is one matrix $`M`$ with

```math
\tau(d)=Md+O(|d|^2),\qquad M^Tn_i=-K_iw_i\ \text{ for all }i.\tag{5}
```

($`M`$ is defined by the two independent rods. For any other rod, $`n_i\cdot Md+w_i\cdot K_id=O(|d|^2)`$ is linear in $`d`$, so it vanishes.)

*Step 3: matrix inequalities.* By (1) for $`p+d`$ and $`p`$ in each material $`a`$, $`K_ad\cdot\tau(d)\ge0`$. By (5) and scaling, $`d\cdot K_aMd\ge0`$ for all $`d`$. So the symmetric part $`\mathrm{sym}(K_aM)=\frac12(K_aM+M^TK_a)`$ is positive semidefinite for each $`a`$.

*Step 4: kernels.* Let $`d_i=p-q_i=K_i^{-1}n_i`$. Then

```math
d_i\cdot K_iMd_i=n_i\cdot Md_i=d_i\cdot M^Tn_i=-d_i\cdot K_iw_i=-n_i\cdot w_i=0.
```

A positive semidefinite form that vanishes at $`d_i`$ has $`d_i`$ in its kernel. So $`\mathrm{sym}(K_iM)d_i=0`$.

*Step 5: $`M=0`$.* By Lemma 5 there are two rods $`i,j`$ at $`p`$ of one class with nonparallel $`n_i,n_j`$. Let $`K_i=c_iK_a`$ and $`K_j=c_jK_a`$. Then $`d_i,d_j`$ are independent and both lie in the kernel of $`\mathrm{sym}(K_aM)`$. So $`\mathrm{sym}(K_aM)=0`$, that is $`K_aM=cJ`$ with a number $`c`$ and 
```math
J=\begin{pmatrix}0&1\\-1&0\end{pmatrix}.
```
Let $`b`$ be a material of the other class. Then

```math
K_bM=cK_bK_a^{-1}J=c\begin{pmatrix}0&p_b/p_a\\-q_b/q_a&0\end{pmatrix}.
```

Its symmetric part has zero diagonal and off-diagonal entry $`\frac c2(p_b/p_a-q_b/q_a)`$. The bracket is not zero, because the classes differ. A positive semidefinite matrix with zero diagonal is zero. So $`c=0`$ and $`M=0`$. By (5) $`K_iw_i=0`$, so $`w_i=0`$ for all $`i`$. $`\square`$

*Remark 1.* The proof uses less than Lemma 5 provides. It holds for an open-cell junction $`p`$ of an off-diagonal cell in any optimizer whose rods at $`p`$ end in the closed cell, as soon as two rods at $`p`$ of one class have nonparallel fluxes. (Then the fluxes span the plane, and the balance at $`p`$ is given.) The rods at $`p`$ may all be of one class, because Step 5 uses the other class only through inequality (1), which holds for every material. The theorem does not need this.

*Remark 2.* The cell must have two classes of materials. In a diagonal cell $`M=cJ`$ passes all tests, and the potential need not be constant.

**Lemma 7.** If an optimizer exists, then there is an optimizer $`\mathcal N'`$ in the following *restricted class*: each rod has both ends in one closed cell, and no rod joins $`H`$ or $`D`$ to a point in the interior of a cell. In such a configuration the neighbours of $`D`$ lie on $`\{u=1,\,2\le v\le3\}`$ or $`\{v=2,\,0\le u\le1\}`$, and those of $`H`$ on $`\{v=1,\,2\le u\le3\}`$ or $`\{u=2,\,0\le v\le1\}`$.

*Proof.* Take $`\mathcal N'`$ from Lemma 5 and a strict $`Z`$ for $`\mathcal N'`$ from Lemma 2(c). Let an open-cell junction $`p`$ be joined to $`D`$. By Lemma 6 $`Z(p)=Z(D)=(0,0)`$. But $`F(p)\gt 0`$. If $`p`$ is joined to $`H`$, then $`Z(p)=(1,s)`$, but $`F(p)\lt 1`$. So neither occurs. A neighbour $`q`$ of $`D`$ lies in the closed cell $`[0,1]\times[2,3]`$, the only one that contains $`D`$. So $`q\ne H`$, and $`q`$ is free and in $`(0,3)^2`$ by Lemma 1(d). It is not in the interior of the cell. So it lies on the side $`u=1`$ or on the side $`v=2`$. For $`H`$ exchange the coordinates. $`\square`$

## 6. The restricted class has ratio at most 9/2

**Lemma 8.** Every balanced configuration in the restricted class has $`I_+\le\frac92I_-`$.

*Proof.* The file `certificate.txt` gives two continuous piecewise quadratic functions $`F,G`$ on $`Q`$. Each band is divided into 7 intervals. Each of the $`21^2`$ small squares is cut into two triangles by the diagonal from its upper left to its lower right corner. The integers in the file, divided by $`10^7`$, are the Bernstein coefficients at the vertices and edge midpoints. Two triangles with a common edge use the same three coefficients on it, so $`F,G`$ are continuous. Each triangle lies in one closed cell. These functions are not required to lie in the box of Lemma 2(a), and they do not: $`F`$ takes values from $`-0.3`$ to $`1.3`$ and $`G`$ from $`-1.5`$ to $`6`$. The box is used only in Lemmas 2, 6 and 7. The argument below uses only pair inequalities and the two terminal values.

*(i) Rods without a terminal.* Let $`X,Y`$ be in one closed cell with matrix $`K_a=\mathrm{diag}(p,q)`$, both different from $`H,D`$, and $`e=Y-X`$. The restriction of $`Z=(F,G)`$ to the segment $`XY`$ is continuous and piecewise quadratic, and

```math
(U_a(Y)-U_a(X))\cdot(Z(Y)-Z(X))=\int_0^1K_ae\cdot DZ(X+te)\,e\,dt.
```

The integrand is the quadratic form at $`e`$ of

```math
S=\begin{pmatrix}pF_u&\tfrac12(pF_v+qG_u)\\\tfrac12(pF_v+qG_u)&qG_v\end{pmatrix}.
```

If the segment runs along an edge, use either adjacent triangle in the cell. The derivative along the edge is the same. On each triangle $`S`$ is an affine function of the point, and the negative semidefinite matrices form a convex cone. So it is enough that $`S`$ is negative semidefinite at the three corners, that is $`F_u\le0`$, $`G_v\le0`$ and $`4pqF_uG_v\ge(pF_v+qG_u)^2`$. `verify.py` checks this in integers for all triangles, corners and pairs $`(p,q)`$ of the cell, 7938 tests in all. So the pair inequality holds for these rods.

*(ii) Rods with a terminal.* We do not use the values of $`F,G`$ at the corners $`H,D`$. We put $`Z(D)=(0,0)`$ and $`Z(H)=(1,9/2)`$. By definition of the class the other end $`X`$ is on one of the two sides named in Lemma 7. On each edge of the triangulation on such a side, $`(U_a(X)-U_a(D))\cdot(Z(X)-Z(D))`$ is a cubic polynomial of one variable, since $`U_a`$ is affine and $`Z`$ is quadratic there. `verify.py` computes its Bernstein coefficients exactly and shows by exact subdivision that it is at most zero. The same is done for $`H`$. These are $`2\cdot2\cdot7\cdot3=84`$ tests.

*(iii) Sum.* No rod joins $`H`$ and $`D`$, since they have no common closed cell. So the pair inequality holds for all rods, with $`Z(D)=(0,0)`$ and $`Z(H)=(1,9/2)`$. Multiply by the factors $`g`$ and sum over the rods. As in (3), the free vertices drop out and the sum is $`I_+-\frac92I_-\le0`$. $`\square`$

## 7. A design above 9/2

The file `design.txt` lists 31 rods in physical units with rational temperatures and integer factors. There are 15 free junctions. `verify.py` checks in exact arithmetic that all net currents vanish at the free junctions in both states, that the graph is connected, and that

```math
4.505874\lt I_+/I_-\lt 4.505875.
```

By Lemma 1(a) the listed temperatures are the steady states. So $`R_*\gt 4.505874\gt 9/2`$. (The proposers' bound $`R_*\gt 4.505700091365`$ would also be enough for the theorem.)

## 8. Proof of the theorem

Suppose that $`R_m=R_*`$ for some $`m`$. By Lemma 9 an optimizer exists. By Lemma 7 there is an optimizer in the restricted class. By Lemma 8 its ratio is at most $`9/2`$. So $`R_*\le9/2`$. This contradicts section 7. Hence $`R_m\lt R_*`$ for all $`m`$, and no finite design has ratio $`R_*`$. Given a finite design with ratio $`r`$, we have $`r\lt R_*`$, so by definition of the supremum another finite design has a ratio larger than $`r`$. $`\square`$

## 9. Scope

The proof does not give the value of $`R_*`$, a rate for $`R_*-R_m`$, or the structure of limits of optimal designs. It uses the given bands and slopes in two places: there are at most two classes in each cell, and the restricted class has a bound below $`R_*`$.

## 10. Comparison with public issue 11442

Issue 11442 on the same problem (DavetheSlayer, "Partial progress", posted 2026-12-28 07:24 UTC, `pc-91199/proof.md` at commit 0e696ba) appeared the same hour as this work. This work is independent of it and uses nothing from it. It does not answer the question. We compare the parts that overlap.

- *Its Theorem 4, part 1.* Suppose an optimal dual $`Z`$ is differentiable at a free vertex $`X`$ in an open off-diagonal cell and $`DZ(X)=0`$. Then $`Z`$ is equal at $`X`$ and at all its neighbours, and for a strictly interior $`Z`$ the vertex $`X`$ is not adjacent to $`H`$ or $`D`$. This is the last step of Lemma 6 together with the use made of it in Lemma 7, under an extra hypothesis on $`Z`$. Steps 1 to 5 of Lemma 6 derive this hypothesis (differentiability at $`p`$ with derivative zero) from balance and tightness.
- *Its Theorem 4, part 2.* If $`Z`$ is differentiable at $`X`$ with $`DZ(X)\ne0`$, then the rods of each class at $`X`$ have one common flux direction, and if also $`F_u\lt 0`$ and $`G_v\lt 0`$, each class balances separately. This is close to case (iii) in the proof of Lemma 5. Our case distinction uses only the fluxes and not $`Z`$.
- *Its Theorem 3B.* The forbidden triangle of the proposers' note is extended to an interior apex, with equal potentials at the three vertices as conclusion. Lemma 6 gives equal potentials for general stars in an off-diagonal cell, not only for triangles.
- *Its Theorem 1.* A step potential gives $`I_+/I_-\le4`$ for networks whose free vertices avoid three polygons. Lemma 8 bounds a different class. There the positions of junctions are free, and the rods are restricted.
- *Its Theorem 5* states what it leaves open: "Deciding whether an optimal global dual $`Z`$ at $`s = R_*`$ can support a finite tight-rod network whose mixing vertices are concentrated on non-differentiable kinks, critical plateaus ($`DZ = 0`$), or the knot grid $`\mathcal{K}`$ is the exact remaining obstruction to resolving PC-91199."

The present proof closes this obstruction. Junctions in open cells are treated without any regularity of $`Z`$ (Lemmas 3 to 6). Junctions on the knot grid need no separate treatment, because Lemma 8 bounds every configuration in which terminals are joined only to points on the knot grid.
