# No infinite cluster up to a universal time after log 2, with regrowth and boundary fires

## 0. Setting, statement, cited facts

**Lattice.** Sites are $`a+be^{i\pi/3}`$ with integers $`a,b`$. The forest is $`H=\{b\ge 1\}`$. The row $`b=0`$ carries the ignition clocks. A site $`x`$ in the row $`b=1`$ is called a lowest site. It has exactly two neighbours in the row $`b=0`$. Write $`t_c=\log 2`$. For an integer $`r\ge 1`$ let $`B_r(w)=\{z:|z-w|\lt r\}`$, so $`B_1(w)=\{w\}`$. For integers $`1\le r\le R`$ let $`A(w,r,R)=B_R(w)\setminus B_r(w)`$. Balls are taken in the full lattice. "Path" means a finite self-avoiding nearest-neighbour path.

**Process.** $`\eta`$ is any process as in the question (Graf, arXiv:1406.1992, Definition 4). $`\eta_{t-}`$ denotes the sitewise left limits. We use only these rules.

- (P1) $`\eta_0=0`$, and a site becomes occupied only at a ring of its growth clock. At a ring it is occupied.
- (P2) If an ignition site rings at $`t`$, then every component of $`\eta_{t-}`$ that contains a neighbour of it is vacant at $`t`$. Every infinite component of $`\eta_{t-}`$ is vacant at $`t`$.
- (P3) If a site is erased at $`t`$, then its component in $`\eta_{t-}`$ is infinite or is adjacent to an ignition site that rings at $`t`$. By (P2) the whole component is then erased at $`t`$.

Translation invariance is not used. Outside a null set no two clocks ring together, and each clock has finitely many rings in bounded time. A càdlàg path with values in $`\{0,1\}`$ has finitely many jumps in bounded time.

**Theorem 1.** There is a deterministic $`\delta\gt 0`$ such that for every such process, almost surely, $`|C_{t-}(v)|\lt \infty`$ for all $`v\in H`$ and all $`0\lt t\le\log 2+\delta`$.

**Corollary 5.** With the same $`\delta`$, almost surely for every $`v\in H`$ there is $`L\lt \infty`$ with $`C_{t-}(v)\subset B_L(v)`$ for all $`0\lt t\le \log 2+\delta`$. The infinite-component rule is a.s. never used up to time $`\log 2+\delta`$. The same $`\delta`$ works when the ignition clocks have any rate $`\zeta\in(0,\infty)`$.

**Static configurations.** $`\omega`$ is the set of sites of $`H`$ whose growth clock rings in $`[0,t_c]`$. It is critical site percolation, density $`1/2`$. For $`\delta\gt 0`$, $`\sigma`$ is the set of sites whose growth clock rings in $`(t_c,t_c+\delta]`$. It has density $`1-e^{-\delta}`$ and is independent of $`\omega`$. We identify sets and $`0/1`$ configurations. Where needed $`\omega`$ and $`\sigma`$ are extended to the full lattice by independent sites of the same densities.

**Arms.** For integers $`1\le r`$ and $`R\ge r+2`$, $`\mathcal A_6(w,r,R)`$ is the event that $`A(w,r,R)`$ contains six disjoint paths, each from a site adjacent to $`B_r(w)`$ to a site adjacent to $`B_R(w)^c`$, with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. For $`R\lt r+2`$ it is the sure event. Put $`\pi_6(r,R)=P(\mathcal A_6(0,r,R))`$. If $`r\le r'\le R'\le R`$ then $`\mathcal A_6(w,r,R)\subset\mathcal A_6(w,r',R')`$.

For a lowest site $`x`$ and $`0\lt \varphi\lt \pi/2`$ let $`K_\varphi(x)`$ be the closed cone with apex $`x`$, vertical axis and half opening $`\varphi`$, that is $`\mathrm{Im}(z-x)\ge|z-x|\cos\varphi`$. We use $`\varphi=60^\circ`$ and $`\varphi=75^\circ`$. $`\pi(r,R)`$ is the probability that $`\omega`$ has an occupied crossing of $`K_{60}(x)\cap A(x,r,R)`$, and $`\pi(R)`$ is the probability that $`x`$ is connected in $`\omega\cap K_{60}(x)\cap B_R(x)`$ to a site adjacent to $`B_R(x)^c`$.

**Cited facts.** $`C,c,\beta\gt 0`$ denote constants that do not depend on scales or positions. They may change from line to line.

- (F1) Russo-Seymour-Welsh bounds at density $`1/2`$, Harris' inequality, and duality on the triangular lattice (for crossings of rectangles and of cone sectors. The version for annuli that Lemma 2 needs is proved in Section 1): if a simply connected region of the lattice is bounded by four consecutive arcs, then either a vacant path joins the first and the third arc, or an occupied path joins the second and the fourth. The same holds for every partition of the sites into two classes.
- (F2) There is a universal power of two $`r_0=2^{i_0}\ge4`$ such that, for all radii that are at least $`r_0`$, $`\pi_6(r_1,r_2)\pi_6(r_2,r_3)\le C\pi_6(r_1,r_3)`$ for $`r_1\lt r_2\lt r_3`$, $`\pi_6(r,2R)\ge c\,\pi_6(r,R)`$, and $`\pi_6(r/2,R)\ge c\,\pi_6(r,R)`$ if $`r/2\ge r_0`$ (Nolin, Near-critical percolation in two dimensions, arXiv:0711.4948, Propositions 15 and 16 there, cited as 16 and 17 in later papers, and arXiv:2210.05642, (2.4) and (2.5)). No arm event with an inner radius below $`r_0`$ is estimated in this proof.
  *Conventions.* Nolin uses rhombi $`S_m=\{|z|_\infty\le m\}`$ in the oblique coordinates $`a,b`$, and he does not prescribe the colours of the end sites of the arms. Since $`\tfrac{\sqrt3}2|z|_\infty\le|z|\le\sqrt3|z|_\infty`$, the rhombic annulus $`2r\le|z|_\infty\le R/2`$ lies in $`A(0,r,R)`$, and $`A(0,r,R)`$ lies in $`r/2\lt |z|_\infty\lt 2R`$. So $`\mathcal A_6(0,r,R)`$ implies his event with radii $`2r`$, $`R/2`$, and it is implied by his event with radii $`r/2`$, $`2R`$, whose free end sites are outside $`A(0,r,R)`$. By his Proposition 15 these two events have probabilities of the same order. So his Propositions 15 and 16 give (F2) for $`\pi_6`$. The same remark applies to (F3).
- (F3) $`\pi_6(r,R)\le C(r/R)^{2+\beta}`$ for some $`\beta\gt 0`$ and $`r_0\le r\lt R`$ (arXiv:2210.05642, (2.12), after colour switching). The exponent is $`35/12`$ (Smirnov and Werner, arXiv:math/0109120, Theorem 4).
- (F4) In cones: $`\pi(r_1,r_2)\pi(r_2,r_3)\le C\pi(r_1,r_3)`$, and $`\pi(\cdot,\cdot)`$ changes by at most a constant factor when a radius is changed by a bounded factor. $`\pi(k)\le C\pi(n)/\pi(k,n)`$ and $`\sum_{k=1}^n\pi(k,n)^{-1}\le Cn`$ (arXiv:2407.13652, (2.9), (2.10) and Lemma 2.1, where $`60^\circ\gt 30^\circ`$ is used, the exponent being $`1/2`$). In particular $`n\pi(n)\ge c`$ and $`\sum_{k\le n}\pi(k)\le Cn\pi(n)`$.
- (F5) Let $`v`$ be a lowest site and $`r\ge1`$. The probability that an ignition neighbour of $`v`$ rings at some $`t\le t_c`$ at which the pure growth configuration (all sites that have rung before $`t`$) has an occupied path in $`H`$ from $`v`$ to distance $`r`$ is at most $`Cr^{-25/24}`$ (arXiv:2407.13652, Lemma 3.1, exponent $`13/12-\varepsilon`$ with $`\varepsilon=1/24`$. That paper places forest and ignition rows one row lower, which is only a shift).

## 1. A deterministic six-arm lemma

This section adapts Lemma 16(i) of Kiss, Manolescu and Sidoravicius (arXiv:1312.7004). It is reproved because we need it for a cluster rooted at the boundary in a general domain, and because we treat the defect differently.

**Three facts on annuli.** Let $`R\ge r+2`$, $`A=B_r(w)`$, $`B=B_R(w)`$ and $`S=B\setminus A`$. No site of $`A`$ is adjacent to $`B^c`$. A crossing of $`S`$ is a path in $`S`$ from a site adjacent to $`A`$ to a site adjacent to $`B^c`$. It is completed by one edge to $`A`$ and one edge to $`B^c`$. For a set $`X`$ of sites let $`\hat X`$ be the union of the sites of $`X`$ and of the edges and closed triangles with all vertices in $`X`$.

*(T1) Regions.* $`Y=\mathbb R^2\setminus(\hat A\cup\widehat{B^c})`$ is an open annulus around $`w`$. Two disjoint completed crossings cut $`Y`$ into exactly two regions, which are simply connected. No lattice edge joins a site of $`S`$ in one region to a site of $`S`$ in the other.

*Proof.* From $`z\ne w`$ there is a lattice direction within $`30^\circ`$ of $`w-z`$. A step in this direction changes $`|z-w|^2`$ by at most $`1-\sqrt3|z-w|\lt 0`$. So $`A`$ and $`B`$ are connected. From $`z\ne w`$ there is also a lattice direction at an angle at most $`30^\circ`$ to $`z-w`$, and steps in this direction increase the distance to $`w`$. So every site of $`A^c`$ or $`B^c`$ is joined to sites far away inside the same set. Hence $`A^c`$ and $`B^c`$ are connected. A point outside $`\hat X`$ lies in the interior of a triangle or an edge that has a vertex outside $`X`$, or is such a vertex, so it is joined to that vertex outside $`\hat X`$. So $`\hat A`$ and $`\widehat{B^c}\cup\{\infty\}`$ are disjoint connected compact subsets of the sphere with connected complements. The complement of their union is an open annulus. A completed crossing is a simple arc in $`Y`$ that joins its two boundary components. Two disjoint arcs of this kind cut an annulus into two simply connected regions. Lattice edges meet only at sites, so an edge between two sites of $`S`$ that are not on the crossings meets neither the crossings nor $`\hat A\cup\widehat{B^c}`$. It stays in one region. $`\square`$

*(T2) Duality in a region.* Let $`c_1,c_2`$ be disjoint crossings of $`S`$, let $`\Omega`$ be one of the two regions, $`S_\Omega`$ the set of sites of $`S`$ in $`\Omega`$, and $`U\subset S_\Omega`$. If $`U`$ contains no crossing of $`S`$, then there is a path in $`S_\Omega\setminus U`$ from a site adjacent to $`c_1`$ to a site adjacent to $`c_2`$, or a site of $`c_1`$ is adjacent to a site of $`c_2`$ (the case of the empty path).

*Proof.* Let $`U_a`$ be the set of sites of $`U`$ that are joined inside $`U`$ to a site adjacent to $`A`$. By assumption no site of $`U_a`$ is adjacent to $`B^c`$. So $`V=A\cup U_a`$ is finite, connected, and has no site in or adjacent to $`B^c`$. Let $`W`$ be the connected component of $`V^c`$ that contains $`B^c`$. Call an edge $`vz`$ with $`v\in V`$, $`z\in W`$ a boundary edge. If a triangle has a boundary edge, its third vertex is in $`V`$, or it is adjacent to $`z\in W`$ and not in $`V`$, so it is in $`W`$. So the triangle has exactly two boundary edges. Joining the midpoints of the two boundary edges in each such triangle gives disjoint simple closed curves. Each boundary edge is crossed by exactly one of them, and no other edge is crossed. Let $`\kappa`$ be one of them. It meets no edge inside $`V`$ and no edge inside $`W`$, so $`V`$ is on one side of $`\kappa`$ and $`W`$ on the other. A boundary edge joins the two sides, so it crosses $`\kappa`$. Hence $`\kappa`$ is the only curve. It separates $`w\in V`$ from $`B^c`$, so it winds once around $`w`$.

Follow the endpoints $`z\in W`$ of the boundary edges along $`\kappa`$. Two successive ones are equal or adjacent, so they form a closed walk $`\rho`$ on lattice edges. Moving each midpoint to $`z`$ along half an edge deforms $`\kappa`$ into $`\rho`$ inside the closed triangles that $`\kappa`$ meets, without touching $`w`$, because $`w\in V`$. So $`\rho`$ winds once around $`w`$. A site $`z`$ of $`\rho`$ is adjacent to $`V`$, so it is not in $`B^c`$, and it is not in $`A`$. So $`\rho`$ runs in $`Y`$. If $`z\in U`$, then $`z`$ is adjacent to $`A`$ or to $`U_a`$, so $`z\in U_a\subset V`$, which is impossible. So all sites of $`\rho`$ in $`\Omega`$ are in $`S_\Omega\setminus U`$.

If $`\rho`$ did not visit $`c_1\cup c_2`$, it would stay in one region by (T1) and would not wind around $`w`$. So it visits $`c_1\cup c_2`$, and between two successive visits it stays in one region. Suppose that no piece of $`\rho`$ between successive visits runs through $`\Omega`$ from one of $`c_1,c_2`$ to the other (a single edge is allowed as a piece). Then each piece in $`\Omega`$ starts and ends on the same completed crossing, and it can be deformed into this crossing, because $`\Omega`$ together with one of the two arcs is simply connected. This deforms $`\rho`$ inside $`Y`$ into a closed curve in $`Y\setminus\Omega`$, which is simply connected. Then $`\rho`$ does not wind around $`w`$, a contradiction. So such a piece exists. Its interior sites, after removal of loops, are the path claimed. If there are none, the piece is an edge between $`c_1`$ and $`c_2`$. $`\square`$

*(T3) Cutting.* Let $`c_1,\tau,c_2,\tau'`$ be disjoint crossings of $`S`$ with $`\tau`$ and $`\tau'`$ in different regions of $`c_1,c_2`$. Let $`r\le r_1`$, $`r_1+2\le R_1\le R`$. Cut each crossing at its first exit from $`B_{R_1}(w)`$, that is, keep the part before it, and then keep the part after the last visit to $`B_{r_1}(w)`$. This gives four disjoint crossings of $`A(w,r_1,R_1)`$, and the parts of $`\tau`$ and $`\tau'`$ are in different regions of the parts of $`c_1`$ and $`c_2`$.

*Proof.* The parts are crossings by construction, and they are disjoint. For the regions, take a simple closed curve in $`Y`$ around $`\hat A`$, so close to $`\hat A`$ that it meets each of the four completed crossings only once, on its first edge. This is possible because the rest of a crossing has positive distance from $`\hat A`$. The first edges of $`c_1`$ and $`c_2`$ divide this curve into two arcs, and each region of $`c_1,c_2`$ contains one of them. So $`\tau,\tau'`$ are in different regions if and only if their first edges leave $`\hat A`$ through different arcs. The first cut does not change the first edges, so the parts after the first cut have the same property in $`B_{R_1}(w)\setminus A`$. The same argument around $`\widehat{B_{R_1}(w)^c}`$ with the last edges applies to the second cut, which does not change the last edges. $`\square`$

**Setting (D).** $`D\subset H`$ is finite. $`\chi`$ is a connected component of $`\omega\cap D`$ that contains a site with a neighbour outside $`D`$. $`\overline\chi`$ is $`\chi`$ together with all sites of $`D`$ adjacent to $`\chi`$. The configuration $`\tilde\omega`$ on $`H`$ is $`0`$ on $`\overline\chi`$ and $`1`$ on $`H\setminus\overline\chi`$. $`\sigma\subset H`$ is arbitrary. $`I,O\subset H`$ are disjoint from $`D`$. $`\gamma`$ is a path from $`I`$ to $`O`$ in $`\tilde\omega\vee\sigma`$ with the least possible number of sites in $`\overline\chi`$. These sites are called passage sites. They satisfy $`\sigma=1`$.

**Defect event.** For integers $`1\le m_1\le m_2`$ let $`\mathcal A_6^*(w,m_1,m_2)`$ be the event that there is an integer $`s\in[m_1,m_2]`$ such that $`\mathcal A_6(w,m_1,s)`$ and $`\mathcal A_6(w,s+2,m_2)`$ both occur (each is the sure event when its annulus has width below 2). It depends only on $`\omega`$ in $`A(w,m_1,m_2)`$.

**Lemma 2.** In setting (D) let $`B_{m_2}(w)\subset D`$. If $`B_{m_1}(w)`$ contains a passage site and $`A(w,m_1,m_2)`$ contains none, then $`\omega\in\mathcal A_6^*(w,m_1,m_2)`$.

*Proof.* If $`m_2\lt m_1+2`$, take $`s=m_2`$. Let $`m_2\ge m_1+2`$ and write $`A=B_{m_1}(w)`$, $`B=B_{m_2}(w)`$, $`S=B\setminus A`$. In this proof a crossing means a crossing of $`S`$.

*(a) Two crossings of $`\gamma`$.* Let $`p\in A`$ be a passage site. The path $`\gamma`$ starts and ends outside $`D`$, so outside $`B`$. Follow $`\gamma`$ from $`p`$ in both directions until it first leaves $`B`$, and in each direction keep the part after the last visit to $`A`$. This gives disjoint crossings $`\gamma_1,\gamma_2`$, and $`p`$ lies between them on $`\gamma`$. Complete each $`\gamma_i`$ by the edges of $`\gamma`$ to $`A`$ and to $`B^c`$. By (T1) the sites of $`S\setminus(\gamma_1\cup\gamma_2)`$ split into the sets $`S'`$ and $`S''`$ of the two regions, and no edge joins $`S'`$ to $`S''`$.

*(b) Sites of $`\gamma`$ in $`S`$ are not in $`\overline\chi`$.* Otherwise they would be passage sites in $`S`$.

*(c) A crossing in $`\chi`$.* The passage site $`p`$ is in $`\overline\chi`$, so it is in $`\chi`$ or has a neighbour in $`\chi`$. By hypothesis $`\chi`$ contains a site $`x`$ with a neighbour outside $`D\supset B`$, so $`x`$ is outside $`B`$ or adjacent to $`B^c`$. As $`\chi`$ is connected, it contains a path from $`p`$ or from a neighbour of $`p`$ to $`x`$. Cut this path at its first site adjacent to $`B^c`$ (up to there it stays in $`B`$), and then keep the part after its last visit to $`A`$. If it never visits $`A`$, it starts at a neighbour of $`p`$, which is adjacent to $`A`$. This gives a crossing $`\tau_1\subset\chi`$. By (b) it avoids $`\gamma_1\cup\gamma_2`$, so it lies in one region, say $`\tau_1\subset S''`$.

*(d) A crossing of $`S'`$ in $`\overline\chi`$.* Suppose there is no crossing contained in $`S'\cap\overline\chi`$. By (T2) with $`U=S'\cap\overline\chi`$ there is a possibly empty path in $`S'\setminus\overline\chi`$ that joins a site adjacent to $`\gamma_1`$ to a site adjacent to $`\gamma_2`$ (if it is empty, a site of $`\gamma_1`$ is adjacent to a site of $`\gamma_2`$). Its sites have $`\tilde\omega=1`$. Replace the part of $`\gamma`$ between the two attachment points by this path. The new walk from $`I`$ to $`O`$ lies in $`\tilde\omega\vee\sigma`$, its passage sites are among those of $`\gamma`$, and $`p`$ is no longer used. A path extracted from it has fewer passage sites than $`\gamma`$. This contradicts the choice of $`\gamma`$. So there is a crossing $`\rho=(\rho_0,\dots,\rho_l)`$ in $`S'\cap\overline\chi`$.

*(e) An occupied crossing of $`S'`$ with at most two consecutive defects.* Let $`W`$ be a connected component of $`\chi\cap S'`$. As $`\chi`$ is connected and contains $`\tau_1\not\subset S'`$, some $`z\in\chi\setminus S'`$ is adjacent to $`W`$. By (b) $`z\notin\gamma_1\cup\gamma_2`$, and $`z\notin S''`$ by (a). So $`z\in A\cup B^c`$. Hence each such $`W`$ has a site adjacent to $`A`$ or a site adjacent to $`B^c`$. Give $`\rho_i`$ the label $`a`$ if $`\rho_i`$ is adjacent to $`A`$, or if it is in or adjacent to a component $`W`$ that has a site adjacent to $`A`$. Give it the label $`b`$ under the same condition with $`B^c`$. Every $`\rho_i`$ has a label. If $`\rho_i\in\chi`$, this is the statement about $`W`$. If $`\rho_i\notin\chi`$, it has a neighbour $`z\in\chi`$, and as above $`z\in S'\cup A\cup B^c`$, which gives a label in each case. $`\rho_0`$ has label $`a`$ and $`\rho_l`$ has label $`b`$. Let $`i`$ be the last index with label $`a`$. If $`i=l`$, then $`\rho_i`$ has both labels. If $`i\lt l`$, then $`\rho_{i+1}`$ has label $`b`$. So there is a walk from a site adjacent to $`A`$ to a site adjacent to $`B^c`$ inside $`S'`$ which uses sites of $`\chi`$ and at most the further sites $`\rho_i,\rho_{i+1}`$ in between. Removing loops in order gives a crossing $`\tau_4\subset S'`$ whose sites are all in $`\chi`$, except at most two sites $`d,d'`$, which are then consecutive.

*(f) Dropping one ring.* If $`\tau_4`$ has no defect put $`s=m_2`$. Otherwise let $`s`$ be the integer part of the smallest distance from $`w`$ to a defect. Then $`m_1\le s\lt m_2`$, and all defects have distance in $`[s,s+2)`$ from $`w`$, because $`|d-d'|=1`$. Hence $`A(w,m_1,s)`$ and $`A(w,s+2,m_2)`$ contain no defect. Let $`(r,R)`$ be $`(m_1,s)`$ or $`(s+2,m_2)`$, with $`R\ge r+2`$. The disjoint crossings $`\tau_1\subset S''`$ and $`\tau_4\subset S'`$ of $`S`$ lie in different regions of $`\gamma_1,\gamma_2`$. Cut the four crossings as in (T3) to disjoint crossings $`\gamma_1',\tau_1',\gamma_2',\tau_4'`$ of $`A(w,r,R)`$. Then $`\tau_1'`$ and $`\tau_4'`$ lie in different regions of $`\gamma_1',\gamma_2'`$. Each of them cuts its region into two parts, so there are four parts, each bounded by one $`\gamma_i'`$ and one of $`\tau_1',\tau_4'`$, and each part is one of the two regions of this pair. The cyclic order is $`\gamma_1',\tau_1',\gamma_2',\tau_4'`$. Moreover $`\tau_1'\cup\tau_4'\subset\chi`$.

Consider two cyclically consecutive crossings, one $`\gamma'\in\{\gamma_1',\gamma_2'\}`$ and one $`\tau'\in\{\tau_1',\tau_4'\}`$, and the part between them. If this part contains no $`\omega`$-vacant crossing, then by (T2), with the vacant sites of this part as $`U`$, an $`\omega`$-occupied path in this part, possibly empty, joins a site adjacent to $`\tau'`$ to a site adjacent to $`\gamma'`$. All its sites lie in $`D`$ and are connected to $`\tau'\subset\chi`$, so they are in $`\chi`$. Then a site of $`\gamma'`$ is adjacent to $`\chi`$, or in $`\chi`$, so it is in $`\overline\chi`$. This contradicts (b). So each of the four parts contains an $`\omega`$-vacant crossing. Together with $`\tau_1'`$ and $`\tau_4'`$ these are six disjoint arms with cyclic colours vacant, occupied, vacant, vacant, occupied, vacant. $`\square`$

## 2. Stability of six arms with passage sites

This section follows the proof of Theorem 5.3 of van den Berg and Nolin (arXiv:2210.05642), for the event defined with $`\mathcal A_6^*`$.

**Definition.** For integers $`1\le n_1\le n_2`$, $`\mathcal F(v,n_1,n_2)`$ is the set of pairs $`(\omega,\sigma)`$ for which there is a set $`Q\subset A(v,n_1,n_2)`$ with $`\sigma=1`$ on $`Q`$ and the following property. For all sites $`w`$ and integers $`1\le m_1\le m_2`$ with $`A(w,m_1,m_2)\subset A(v,n_1,n_2)\setminus Q`$ and [$`B_{m_1}(w)\supset B_{n_1}(v)`$ or $`B_{m_1}(w)\cap Q\ne\emptyset`$], we have $`\omega\in\mathcal A_6^*(w,m_1,m_2)`$.

The event depends only on $`\omega,\sigma`$ in $`A(v,n_1,n_2)`$ and is increasing in $`\sigma`$. Two facts follow from the definition.

- (R1) If $`n_1\le m_1\le m_2\le n_2`$ then $`\mathcal F(v,n_1,n_2)\subset\mathcal F(v,m_1,m_2)`$. Use $`Q'=Q\cap A(v,m_1,m_2)`$. An annulus allowed for $`Q'`$ avoids $`Q`$, since it lies in $`A(v,m_1,m_2)`$. If its inner ball contains $`B_{m_1}(v)`$, it contains $`B_{n_1}(v)`$.
- (R2) If $`\mathcal F(v,n_1,n_2)`$ holds with $`Q`$, $`w\in Q`$ and $`A(w,m_1,m_2)\subset A(v,n_1,n_2)`$, then $`\mathcal F(w,m_1,m_2)`$ holds. Use $`Q'=Q\cap A(w,m_1,m_2)`$. If the inner ball of an annulus contains $`B_{m_1}(w)`$, it contains $`w\in Q`$.

**Theorem 3.** There are universal $`d\in(0,1)`$ and $`C\lt \infty`$ such that, if $`\sigma`$ has density at most $`d`$, then $`P(\mathcal F(v,n_1,n_2))\le C\,(1+\log(n_2/n_1))\,\pi_6(n_1,n_2)`$ for all $`r_0\le n_1\le n_2`$, with $`r_0=2^{i_0}`$ from (F2).

*Proof.* First, $`P(\mathcal A_6^*(0,m_1,m_2))\le C(1+\log(m_2/m_1))\pi_6(m_1,m_2)`$ for $`r_0\le m_1\le m_2`$. Let $`s`$ be as in the definition and $`2^k\le s\lt 2^{k+1}`$. Then $`s+2\le2^{k+2}`$, so $`\mathcal A_6(0,m_1,2^k)`$ (if $`2^k\gt m_1`$) and $`\mathcal A_6(0,2^{k+2},m_2)`$ (if $`2^{k+2}\lt m_2`$) occur. They are independent. By (F2) the product of their probabilities is at most $`C\pi_6(m_1,m_2)`$. There are at most $`C(1+\log(m_2/m_1))`$ values of $`k`$.

By (R1) and (F2) it is enough to treat $`v=0`$, $`n_1=2^i`$, $`n_2=2^j`$, $`i_0\le i\le j`$. Write $`q(i,j)`$ for the probability and $`\pi_{i,j}=\pi_6(2^i,2^j)`$. We show $`q(i,j)\le C(1+j-i)\pi_{i,j}`$ by induction on $`j`$, and for fixed $`j`$ on $`j-i`$. For $`j-i\le8`$ it holds with some $`C=C_8`$, because $`\pi_{i,j}`$ is then bounded below by (F1). Let $`j-i\ge9`$.

If $`\mathcal F(0,2^i,2^j)`$ holds with $`Q`$ and $`Q\cap A(0,2^{i+3},2^{j-3})=\emptyset`$, then $`\mathcal A_6^*(0,2^{i+3},2^{j-3})`$ holds. This has probability at most $`c_0(1+j-i)\pi_{i,j}`$.

Otherwise there are $`k`$ with $`i+3\le k\le j-4`$ and $`w\in Q`$ with $`2^k\le|w|\lt 2^{k+1}`$. Then $`\sigma_w=1`$. As $`k-1\gt i\ge i_0`$, the radius $`2^{k-1}`$ is above $`r_0`$. The annulus $`A(w,r_0,2^{k-1})`$ lies in $`\{2^{k-1}\le|z|\lt \tfrac52 2^k\}\subset A(0,2^i,2^j)`$, so $`\mathcal F(w,r_0,2^{k-1})`$ holds by (R2). By (R1), $`\mathcal F(0,2^i,2^{k-2})`$ and $`\mathcal F(0,2^{k+2},2^j)`$ hold. The three events and $`\{\sigma_w=1\}`$ depend on disjoint sets of sites, so they are independent. All three pairs $`(i_0,k-1)`$, $`(i,k-2)`$, $`(k+2,j)`$ come earlier in the induction. There are at most $`c_14^k`$ sites $`w`$. So this case has probability at most

```math
c_1d\sum_{k=i+3}^{j-4}4^kC^3\,k\,(k-1-i)(j-k-1)\,\pi_{i_0,k-1}\,\pi_{i,k-2}\,\pi_{k+2,j}
\le c_2C^3d\,(1+j-i)\,\pi_{i,j}\sum_{k\ge3}k^24^k2^{-(2+\beta)k}.
```

Here (F2) gives $`\pi_{i,k-2}\pi_{k+2,j}\le C'\pi_{i,j}`$ and (F3) gives $`\pi_{i_0,k-1}\le C'2^{-(2+\beta)k}`$, where $`C'`$ may depend on the universal number $`r_0`$. The factor $`k`$ bounds $`1+(k-1-i_0)`$. The last sum is finite. Hence $`q(i,j)\le(c_0+c_3C^3d)(1+j-i)\pi_{i,j}`$. Fix $`C=\max(C_8,2c_0,1)`$ and then $`d\in(0,1)`$ with $`c_3C^2d\le1/2`$. The induction closes. $`\square`$

From now on $`d`$ is this constant, and

```math
\boxed{\ \delta:=-\log(1-d)\gt 0.\ }
```

Then $`\sigma`$ has density exactly $`d`$. No other choice of $`\delta`$ is made below.

## 3. The rooted crossing bound

**Geometry.** Let $`n`$ be an integer and $`\|z\|=\max(|\mathrm{Re}z|,\mathrm{Im}z)`$. All $`n`$ below are at least a universal $`n_0`$, which is increased when needed. Let $`X_n`$ be the lowest sites $`x`$ with $`|\mathrm{Re}x+2n|\le n/32`$, and $`Y_n`$ the lowest sites $`y`$ with $`|\mathrm{Re}y-2n|\le n/32`$. For $`x\in X_n,y\in Y_n`$ define

- $`D_x=K_{75}(x)\cap B_{n/4}(x)`$, $`D_y`$ in the same way (radii $`n/4`$ and similar ones mean real radii in the obvious sense),
- $`D_{\rm b}=\{z:\tfrac32n\le\|z\|\le\tfrac52n,\ \mathrm{Im}z\ge n/32\}`$ and $`D=D_x\cup D_y\cup D_{\rm b}`$,
- $`\mathrm{Bulk}=\{z:\tfrac74n\le\|z\|\le\tfrac94n,\ \mathrm{Im}z\ge n/16\}`$,
- $`I=\{z\in H:\|z\|\lt \tfrac32n\}`$ and $`O=\{z\in H:\|z\|\gt \tfrac52n\}`$.

Then $`D\subset\{\tfrac32n\le\|z\|\le\tfrac52n\}`$, so $`D`$ is disjoint from $`I`$ and $`O`$. We use these inclusions.

- (G1) The only lowest sites in $`D`$ are $`x`$ and $`y`$. The cone $`K_{75}(x)`$ meets the row of $`x`$ only in $`x`$.
- (G2) If $`u\in K_{60}(x)`$ and $`m=|u-x|\lt n/8`$, then $`B_{m/8}(u)\subset D_x`$. The distance from $`u`$ to the complement of $`K_{75}(x)`$ is at least $`m\sin15^\circ\gt m/4`$, and $`m+m/8\lt n/4`$.
- (G3) If $`u\in\mathrm{Bulk}`$, then $`B_{n/32}(u)\subset D_{\rm b}`$.
- (G4) If $`u\in K_{60}(x)`$ and $`n/8\le|u-x|\lt n/4`$, then $`u\in\mathrm{Bulk}`$. The height is above $`n/16`$, it is below $`n/4+1`$, and $`|\mathrm{Re}u+2n|\le n/32+(n/4)\sin60^\circ\lt n/4`$.

**Events.** Let $`\mathrm{Arm}(x)`$ be the event that $`x`$ is connected in $`\omega\cap K_{60}(x)\cap B_{n/4}(x)`$ to a site adjacent to $`B_{n/4}(x)^c`$. By (F4) its probability is between $`c\pi(n)`$ and $`C\pi(n)`$. Let $`J=J_{x,y}`$ be the event that $`\omega`$ contains these three kinds of paths.

- In $`K_{60}(x)\cap A(x,n/8,n/4)`$, an occupied path that meets every path in $`K_{60}(x)\cap B_{n/4}(x)`$ from $`B_{n/8}(x)`$ to a site adjacent to $`B_{n/4}(x)^c`$. The same at $`y`$.
- A vertical occupied crossing of $`\{|\mathrm{Re}(z-x)|\le n/32,\ n/9\le\mathrm{Im}z\le\tfrac{17}8n\}`$, and the same at $`y`$.
- A horizontal occupied crossing of $`\{|\mathrm{Re}z|\le\tfrac{17}8n,\ 1.9n\le\mathrm{Im}z\le2.1n\}`$.

All these paths lie in Bulk (for the first kind by (G4)). The vertical crossing at $`x`$ starts within distance $`n/8`$ of $`x`$, since $`1/81+1/1024\lt 1/64`$, and while it is within distance $`n/4`$ of $`x`$ it stays in $`K_{60}(x)`$. So it meets the first path at $`x`$. It also meets the horizontal crossing. Finitely many crossings of regions of bounded shape are involved, so $`P(J)\ge c`$ by (F1). All events are increasing in $`\omega`$, and $`\mathrm{Arm}(x)`$ and $`\mathrm{Arm}(y)`$ use disjoint sets of sites. By Harris' inequality

```math
P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J)\ge c_J\,\pi(n)^2.\tag{3.1}
```

On this event there is an occupied path $`\Gamma`$ from $`x`$ to $`y`$ with

```math
\Gamma\subset(K_{60}(x)\cap B_{n/8}(x))\cup(K_{60}(y)\cap B_{n/8}(y))\cup\mathrm{Bulk}\subset D.\tag{3.2}
```

Choose $`\Gamma`$ by a fixed rule. Let $`\chi`$ be the component of $`x`$ in $`\omega\cap D`$. Then $`\Gamma\subset\chi`$, and $`x`$ has a neighbour in the row $`b=0`$, outside $`D`$. So we are in setting (D) with $`\tilde\omega=0`$ on $`\overline\chi`$ and $`\tilde\omega=1`$ on the rest of $`H`$. Note that $`\tilde\omega=1`$ on all of $`H\setminus D`$.

Every path in $`H`$ from $`I`$ to $`O`$ contains a site of $`\Gamma`$. Close $`\Gamma`$ by a curve from $`y`$ to $`x`$ below the forest. This Jordan curve separates $`I`$ from $`O`$, because $`\Gamma`$ stays in the half frame $`\{\tfrac32n\le\|z\|\le\tfrac52n\}`$ and joins its left foot to its right foot. A lattice path that crosses it in $`H`$ shares a site with $`\Gamma`$, since edges do not cross.

Let $`\mathrm{NC}`$ be the event that $`\tilde\omega\vee\sigma`$ contains no path from $`I`$ to $`O`$. Whether it occurs depends only on $`\omega`$ and $`\sigma`$ in $`D`$.

**Proposition 4.** There are universal constants $`m_0`$, $`n_0`$ and $`c_*\gt 0`$ such that for $`n\ge n_0`$, $`x\in X_n`$, $`y\in Y_n`$, with $`S_0=\{\sigma=0`$ on $`D\cap(B_{m_0}(x)\cup B_{m_0}(y))\}`$,

```math
P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC})\ge c_*\,\pi(n)^2 .
```

More precisely, let $`\mathrm{Cr}`$ be the event that $`\mathrm{Arm}(x)`$, $`\mathrm{Arm}(y)`$ and $`J`$ occur and $`\mathrm{NC}`$ fails. Then for some $`\lambda\gt 0`$, for all $`8r_0\le m_0\le n/8`$,

```math
P(\mathrm{Cr}\mid S_0)\le C\,(m_0^{-\lambda}+n^{-\lambda})\,\pi(n)^2 .\tag{3.3}
```

*Proof.* Suppose $`\mathrm{Cr}\cap S_0`$ occurs. Let $`\gamma`$ be a path from $`I`$ to $`O`$ in $`\tilde\omega\vee\sigma`$ with the fewest passage sites. It contains a site $`u\in\Gamma`$. As $`\Gamma\subset\chi`$, $`u`$ is a passage site, so $`\sigma_u=1`$. By $`S_0`$, $`|u-x|\ge m_0`$ and $`|u-y|\ge m_0`$.

*Claim.* If $`B_R(u)\subset D`$ with an integer $`R\ge1`$, then $`(\omega,\sigma)\in\mathcal F(u,1,R)`$. Take for $`Q`$ the passage sites in $`A(u,1,R)`$. Let $`A(w,m_1,m_2)`$ be an annulus as in the definition of $`\mathcal F`$. If $`m_2\lt m_1+2`$ there is nothing to show. Otherwise $`B_{m_2}(w)\subset B_R(u)`$. For $`z\in B_{m_1}(w)`$, move from $`z`$ in a lattice direction and in the opposite one. The first sites at distance at least $`m_1`$ from $`w`$ have distance less than $`m_1+1`$, so they are in $`A(w,m_1,m_2)\subset B_R(u)`$, and $`z`$ lies on the segment between them. A Euclidean ball is convex. So $`B_{m_2}(w)\subset D`$. The inner ball $`B_{m_1}(w)`$ contains a passage site, namely $`u`$ if it contains $`B_1(u)=\{u\}`$, and otherwise a site of $`Q`$. The annulus contains no passage site. Lemma 2 gives $`\omega\in\mathcal A_6^*(w,m_1,m_2)`$, which is the claim.

By (3.2) one of three cases holds.

*Case 1.* $`u\in K_{60}(x)`$ and $`m:=|u-x|\in[m_0,n/8)`$. Put $`R=\lfloor m/8\rfloor\ge r_0`$. By (G2), the claim and (R1), $`\mathcal F(u,r_0,R)`$ occurs. It depends on sites whose distance from $`x`$ is in $`[\tfrac78m,\tfrac98m]`$. The event $`\mathrm{Arm}(x)`$ implies an occupied arm from $`x`$ in $`K_{60}(x)\cap B_{m/2}(x)`$ and an occupied crossing of $`K_{60}(x)\cap A(x,2m,n/4)`$. These two events, $`\mathcal F(u,r_0,R)`$ and $`\mathrm{Arm}(y)`$ use disjoint sites. By (F4), Theorem 3 and (F3),

```math
P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap\mathcal F(u,r_0,R))\le C\pi(m/2)\,\pi(2m,n/4)\,\pi(n)\,P(\mathcal F(u,r_0,R))\le C\pi(n)^2(1+\log m)\,m^{-2-\beta}.
```

*Case 2.* The same with $`y`$ in place of $`x`$.

*Case 3.* $`u\in\mathrm{Bulk}`$. Put $`R=\lfloor n/32\rfloor`$. For $`n\ge n_0`$ we have $`R\ge r_0`$. By (G3), the claim and (R1), $`\mathcal F(u,r_0,R)`$ occurs. As $`\mathrm{Im}u\ge n/16`$, the ball $`B_R(u)`$ does not meet $`B_{n/64}(x)`$ or $`B_{n/64}(y)`$ for $`n\ge n_0`$. The arms of $`x`$ and $`y`$ to distance $`n/64`$ and $`\mathcal F(u,r_0,R)`$ are independent. The probability is at most $`C\pi(n)^2(1+\log n)n^{-2-\beta}`$.

The arm events do not depend on $`\sigma`$, $`\mathcal F`$ is increasing in $`\sigma`$ and $`S_0`$ is decreasing in $`\sigma`$. By Harris' inequality for $`\sigma`$ with $`\omega`$ fixed, conditioning on $`S_0`$ does not increase the three probabilities. Sum over $`u`$. There are at most $`C4^k`$ sites with $`2^k\le|u-x|\lt 2^{k+1}`$ and at most $`Cn^2`$ sites in Bulk. This gives

```math
P(\mathrm{Cr}\mid S_0)\le C\pi(n)^2\Big(\sum_{2^{k+1}\ge m_0}(1+k)2^{-\beta k}+(1+\log n)n^{-\beta}\Big),
```

which is (3.3) with any $`\lambda\lt \beta`$. Now choose $`m_0`$ and then $`n_0`$ so that the right side is at most $`\tfrac12c_J\pi(n)^2`$. Since $`S_0`$ is independent of $`\omega`$, (3.1) gives

```math
P(\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC})\ge P(S_0)\,(c_J-\tfrac12c_J)\,\pi(n)^2,
```

and $`P(S_0)\ge(1-d)^{Cm_0^2}\gt 0`$. $`\square`$

*Remark.* The bound does not become small when $`n`$ grows, because the tips cost a constant factor. This is why the sites close to $`x`$ and $`y`$ are treated by $`S_0`$. The estimate is uniform in $`n`$, which is what the scale argument needs.

## 4. One scale

Let $`\mathrm{Loc}_n=\{z:n\le\|z\|\le4n\}`$ (rows $`b\ge0`$) and $`0\lt s\le\delta`$. For $`x\in X_n,y\in Y_n`$ and a constant $`d_0\ge1`$ let $`N_{x,y}`$ be the event that

- (i) no ignition site within distance $`d_0`$ of $`x`$ or $`y`$ rings in $`[0,t_c]`$, and
- (ii) there is no other ignition site $`z\in\mathrm{Loc}_n`$ that rings at a time $`t\le t_c`$ at which a pure growth path in $`(H\cap\mathrm{Loc}_n)\setminus D`$ joins a neighbour of $`z`$ to a site adjacent to $`D`$.

Let $`T_x`$ be the event that an ignition neighbour of $`x`$ rings in $`(t_c,t_c+s]`$, so $`P(T_x)=1-e^{-2s}`$. Put

```math
E_{x,y}=\mathrm{Arm}(x)\cap\mathrm{Arm}(y)\cap J\cap S_0\cap\mathrm{NC}\cap N_{x,y}\cap T_x,\qquad E_n=\bigcup_{x\in X_n,\,y\in Y_n}E_{x,y}.
```

Let $`G_n`$ be the event that some ignition site $`z`$ rings at a time $`t\le t_c`$ at which a pure growth path joins a neighbour of $`z`$ to the half frame $`\{z'\in H:\tfrac32n\le\|z'\|\le\tfrac52n\}`$, where $`|z|\lt n`$, or $`|z|\gt 4n`$, or the path leaves $`\mathrm{Loc}_n`$.

**Lemma 6.** (a) $`P(G_n)\le Cn^{-1/24}`$ for $`n\ge n_0`$. (b) For each $`s\in(0,\delta]`$ there is $`c(s)\gt 0`$ with $`P(E_n)\ge c(s)`$ for all $`n\ge n_0`$, where $`n_0`$ does not depend on $`s`$. (c) $`E_n`$ depends only on the clocks of sites in $`\mathrm{Loc}_n`$. (d) On $`E_{x,y}\setminus G_n`$, and outside a null set, no site of $`D`$ is erased in $`\eta`$ during $`[0,t_c]`$.

*Proof.* (a) If $`|z|\le4n`$, a path as in the definition of $`G_n`$ reaches distance at least $`n/4`$ from its first site. For $`|z|\lt n`$ the half frame is at distance at least $`n/2`$ from $`z`$. For $`n\le|z|\le4n`$ the path contains a site of the half frame and a site with $`\|\cdot\|\lt n`$ or $`\|\cdot\|\gt 4n`$, and these are at distance at least $`n/2`$. If $`|z|\gt 4n`$ the path reaches distance at least $`|z|-\tfrac52n-1\ge\tfrac14|z|`$. By (F5) and a union bound $`P(G_n)\le Cn\cdot n^{-25/24}+C\sum_{k\gt 4n}k^{-25/24}\le Cn^{-1/24}`$.

(b) *First moment.* $`N_{x,y}`$ depends on growth clocks outside $`D`$ and on ignition clocks up to $`t_c`$. $`T_x`$ depends on ignition clocks after $`t_c`$. The other events depend on growth clocks in $`D`$. So the three groups are independent. Parts (i) and (ii) use different ignition clocks, so they are independent of each other. $`P(\text{(i)})\ge e^{-Cd_0t_c}`$. For (ii), let $`z`$ be an ignition site with distances $`k_x,k_y\gt d_0`$ from $`x`$ and $`y`$. Its distance to $`D_x`$ is at least $`k_x\cos75^\circ-2\ge k_x/5`$ when $`d_0`$ is large, similarly for $`D_y`$, and its distance to $`D_{\rm b}`$ is at least $`n/32`$. So a path as in (ii) has reach at least $`c\min(k_x,k_y,n)`$ from its first site. By (F5) the probability that (ii) fails is at most $`C\sum_{k\ge d_0}k^{-25/24}+Cn\cdot n^{-25/24}\le Cd_0^{-1/24}+Cn^{-1/24}`$. This is at most $`1/2`$ for a fixed large $`d_0`$ and $`n\ge n_0`$. So $`P(N_{x,y})\ge c`$. With Proposition 4, $`P(E_{x,y})\ge c\,(1-e^{-2s})\,\pi(n)^2`$.

*Second moment.* Let $`Z`$ be the number of pairs $`(x,y)`$ for which $`E_{x,y}`$ occurs. Then $`E Z\ge c(1-e^{-2s})\,n^2\pi(n)^2`$. Moreover $`E_{x,y}\cap E_{x',y'}\subset(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\cap(\mathrm{Arm}(y)\cap\mathrm{Arm}(y'))`$, and the two brackets are independent. For $`k=|x-x'|\ge1`$, which is at most $`n/16`$, the arms of $`x`$ and $`x'`$ imply arms from $`x`$ and from $`x'`$ to distance $`k/2`$ and a crossing of $`K_{60}(x)\cap A(x,2k,n/4)`$. These use disjoint sites. For $`k=1`$ and $`k=2`$ the first two arms only say that $`x`$ and $`x'`$ are occupied. So

```math
P(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\le C\pi(k)^2\pi(2k,n/4)\le C\pi(k)\pi(n).
```

Summing over $`x,x'\in X_n`$ and using (F4), $`\sum_{x,x'}P(\mathrm{Arm}(x)\cap\mathrm{Arm}(x'))\le Cn\pi(n)\big(1+\sum_{k\le n}\pi(k)\big)\le C(n\pi(n))^2`$. Hence $`E Z^2\le C(n\pi(n))^4`$, and $`P(E_n)=P(Z\gt 0)\ge(EZ)^2/E Z^2\ge c(1-e^{-2s})^2=:c(s)`$.

(c) $`D\subset\mathrm{Loc}_n`$, and the ignition sites within $`d_0`$ of $`x`$ or $`y`$ are in $`\mathrm{Loc}_n`$ for $`n\ge n_0`$. The rest is in the definitions.

(d) By (P1) the occupied sites of $`\eta_{t-}`$ are contained in the pure growth configuration at $`t-`$. For $`t\le t_c`$ the latter is contained in $`\omega`$, which a.s. has no infinite component. So up to $`t_c`$ a site is erased only by an ignition. Suppose a site $`w\in D`$ is erased at $`t\le t_c`$. Then some ignition site $`z`$ rings at $`t`$, and a pure growth path joins a neighbour $`v`$ of $`z`$ to $`w`$. Stop this path at its first site in $`D`$. If $`v\in D`$, then $`v\in\{x,y\}`$ by (G1), so $`z`$ is within distance $`1\le d_0`$ of $`x`$ or $`y`$, against (i). Otherwise the part before $`D`$ is a path in $`H\setminus D`$ from $`v`$ to a site adjacent to $`D`$. If $`z\in\mathrm{Loc}_n`$ and this part stays in $`\mathrm{Loc}_n`$, then (i) or (ii) fails. If not, the path up to its first site in $`D`$ shows that $`G_n`$ occurs, since $`D`$ is in the half frame. $`\square`$

## 5. The burnt semicircuit blocks until $`t_c+\delta`$

**Lemma 7.** Outside a null set the following holds on $`E_{x,y}\setminus G_n`$. There is a time $`\tau\in(t_c,t_c+s]`$ such that $`\eta_{t-}\le\tilde\omega\vee\sigma`$ on $`H`$ for all $`t\in(\tau,t_c+\delta]`$. In particular $`\eta_{t-}`$ contains no path from $`I`$ to $`O`$ for these $`t`$.

*Proof.* Every site of $`\chi`$ is in $`\omega\cap D`$, so it rang by $`t_c`$. By Lemma 6(d) it was not erased by $`t_c`$. So $`\chi`$ is fully occupied at $`t_c`$. Let $`\tau`$ be the first time after $`t_c`$ at which a site of $`\chi`$ is erased. It exists and $`\tau\le t_c+s`$. Indeed, by $`T_x`$ an ignition neighbour of $`x`$ rings at some $`t'\in(t_c,t_c+s]`$. If no site of $`\chi`$ is erased in $`(t_c,t')`$, then $`x`$ is occupied at $`t'-`$ and (P2) erases it at $`t'`$. As $`\chi`$ is finite, the minimum is attained.

At $`\tau-`$ all sites of $`\chi`$ are occupied. As $`\chi`$ is connected, it lies in one component of $`\eta_{\tau-}`$. One of its sites is erased at $`\tau`$, so by (P3) the whole component is erased, and all of $`\chi`$ is vacant at $`\tau`$. This holds for a fire from any ignition site, near or far, and also for the infinite-component rule.

Let $`t\in(\tau,t_c+\delta]`$ and let $`u`$ be occupied in $`\eta_{t-}`$. If $`u\in\chi`$, then $`u`$ was vacant at $`\tau`$, so by (P1) its clock rang in $`(\tau,t)`$ and $`\sigma_u=1`$. If $`u\in\overline\chi\setminus\chi`$, then $`u\in D`$ is adjacent to $`\chi`$ and not in $`\chi`$, so $`\omega_u=0`$. Its clock did not ring by $`t_c`$. So it rang in $`(t_c,t)`$ and $`\sigma_u=1`$. If $`u\notin\overline\chi`$, then $`\tilde\omega_u=1`$. This proves the comparison. The last statement follows from $`\mathrm{NC}`$. $`\square`$

## 6. Proof of Theorem 1 and Corollary 5

Fix $`v\in H`$ and $`\varepsilon\gt 0`$. Constants are chosen in the order $`k,K,s,n_1,M`$.

1. Let $`v\in B_k(0)`$. By (F1) there is $`K`$ such that, with probability at least $`1-\varepsilon/4`$, $`\omega`$ has a vacant path in $`H\cap A(0,k,K)`$ that separates $`v`$ from all sites of $`H`$ outside $`B_K(0)`$.
2. Choose $`s\in(0,\delta]`$ such that with probability at least $`1-\varepsilon/4`$ no site of $`H\cap B_K(0)`$ rings in $`(t_c,t_c+s]`$.
3. Let $`n_j=8^jn_1`$ for $`j\ge1`$ with $`n_1\ge\max(n_0,K)`$ so large that $`\sum_{j\ge1}P(G_{n_j})\le\varepsilon/4`$. This is possible by Lemma 6(a).
4. The sets $`\mathrm{Loc}_{n_j}`$ are disjoint, so by Lemma 6(b) and (c) the events $`E_{n_j}`$ are independent with probability at least $`c(s)`$. Choose $`M`$ with $`(1-c(s))^M\le\varepsilon/4`$.

With probability at least $`1-\varepsilon`$ the events of steps 1 and 2 occur, no $`G_{n_j}`$ with $`j\le M`$ occurs, and $`E_{x,y}`$ occurs for some pair $`(x,y)`$ at some scale $`n=n_j`$, $`j\le M`$. Assume this, outside the null sets used before. Let $`\tau`$ be as in Lemma 7.

- $`0\lt t\le t_c+s`$. Sites of the vacant path of step 1 did not ring by $`t_c`$, and by step 2 they do not ring in $`(t_c,t_c+s]`$. By (P1) they are vacant at $`t-`$. So $`C_{t-}(v)\subset B_K(0)`$.
- $`\tau\lt t\le t_c+\delta`$. As $`|v|\lt k\le K\le n`$, we have $`v\in I`$. By Lemma 7 no path in $`\eta_{t-}`$ joins $`I`$ to $`O`$. So $`C_{t-}(v)\subset H\setminus O`$, a finite set.

As $`\tau\le t_c+s`$, these cases cover all $`t\in(0,t_c+\delta]`$. In both cases $`C_{t-}(v)`$ is contained in one finite set that does not depend on $`t`$. So with probability at least $`1-\varepsilon`$ the sets $`C_{t-}(v)`$, $`0\lt t\le t_c+\delta`$, are all contained in one ball $`B_L(v)`$ with $`L\lt \infty`$. Let $`\varepsilon\to0`$ and take the intersection over the countably many $`v`$. This proves Theorem 1 and the first statement of Corollary 5. The number $`\delta`$ was fixed after Theorem 3 and depends neither on the process nor on $`v`$ or $`\varepsilon`$.

The infinite-component rule acts at $`t`$ only if some $`C_{t-}(v)`$ is infinite. So a.s. it never acts up to $`t_c+\delta`$. This proves the second statement of Corollary 5.

*Ignition rate $`\zeta\in(0,\infty)`$.* Let the ignition clocks have rate $`\zeta`$ and the growth clocks rate one. We go through the proof.

- Sections 1 and 2 and Proposition 4 concern only $`\omega`$ and $`\sigma`$, which are functions of the growth clocks. So $`r_0`$, $`d`$, $`\delta`$, $`m_0`$, $`c_*`$ and the $`n_0`$ of Proposition 4 do not depend on $`\zeta`$.
- (F5) holds with the bound $`C\zeta r^{-25/24}`$. This is the form of Lemma 3.1 in arXiv:2407.13652, which is stated for each $`\zeta\in(0,\infty)`$.
- Lemma 6(a) becomes $`P(G_n)\le C\zeta n^{-1/24}`$, by the same union bound.
- In Lemma 6(b), $`P(\text{(i)})\ge e^{-C\zeta d_0t_c}`$, and (ii) fails with probability at most $`C\zeta(d_0^{-1/24}+n^{-1/24})`$. Choose $`d_0=d_0(\zeta)`$ and then $`n_0(\zeta)`$ so that this is at most $`1/2`$. Then $`P(N_{x,y})\ge c(\zeta)\gt 0`$. Also $`P(T_x)=1-e^{-2\zeta s}\gt 0`$. The three groups of clocks are still independent, and the second moment uses only the arms. So $`P(E_n)\ge c(s,\zeta)\gt 0`$ for $`n\ge n_0(\zeta)`$.
- Lemma 6(c), Lemma 6(d) and Lemma 7 are statements about single realisations, and the rate does not enter.
- In Section 6 the choices of $`K`$ and $`s`$ use growth clocks only. The choices of $`n_1`$ and $`M`$ use $`P(G_n)\le C\zeta n^{-1/24}`$ and $`c(s,\zeta)`$. Both are possible for fixed $`\zeta`$.

So the conclusion holds up to the same time $`t_c+\delta`$. The case $`\zeta=\infty`$ is not covered. $`\square`$

**Consequence.** Graf (arXiv:1406.1992, after Definition 4) states that extended processes exist. Restricted to $`[0,t_c+\delta]`$ such a process a.s. obeys the boundary-ignition rules alone. So a forest-fire process with regrowth and without the infinite-component rule exists on this longer interval. Uniqueness in law is not claimed.

## 7. What is new and what is not

- Known: the scheme of Sections 4 to 6, which follow the proof of Theorem 1.4 in arXiv:2407.13652 closely, the marks, the second moment over cone sites, and the theorem without regrowth (arXiv:2407.13652, Theorem 1.4 and its proof), and the finite hexagon with regrowth (Theorem 1.3 there). Known: six arms with passage sites in the bulk (arXiv:1312.7004, Lemma 16 and Theorem 4, and arXiv:2210.05642, Theorems 5.3 and 5.7).
- New: Proposition 4, the bound for crossings through a burnt cluster that is rooted at the real line by two critical arms, uniformly in the scale and relative to the probability of the arms. New: Theorem 1 and Corollary 5 for the process with regrowth, which arXiv:2407.13652 states as a belief.
- Not given: a numerical value of $`\delta`$, and any statement for times beyond $`\log2+\delta`$.
