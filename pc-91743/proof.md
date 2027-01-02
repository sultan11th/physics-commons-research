# The single source avalanche ends at most 16 n^(3/2) rounds after its centre count

## 1. Statement

**Model.** Put $`n`$ grains on the origin of $`\mathbb Z^2`$. A site with at least 4 grains is unstable. In each round every unstable site topples once and sends one grain to each of its four neighbours. $`T(n)`$ is the number of rounds until nothing moves, $`u_t(x)`$ is the number of topplings at $`x`$ in the first $`t`$ rounds, $`u_n(x)`$ is the final number, and $`D=\lbrace x: u_n(x)\ge1\rbrace`$. For a function $`f`$ put $`\Delta f(x)=\sum_{y\sim x}f(y)-4f(x)`$.

**Box model.** $`Q_R=[-R,R]^2\cap\mathbb Z^2`$ with $`R\ge0`$. Only sites of $`Q_R`$ topple, and grains that leave $`Q_R`$ are lost. Put $`K_R=16(R+1)(2R+1)^2`$.

**Theorem 1 (every configuration in a box).** Let a configuration on $`Q_R`$ have at most 7 grains at each site. Then parallel toppling stops after at most $`2K_R=32(R+1)(2R+1)^2`$ rounds. The same bound holds if only the sites of a subset $`W\subset Q_R`$ topple, for example of the disc $`|x|\le R`$.

**Theorem 2 (single source).** For every $`n\ge1`$

```math
u_n(0)\le T(n)\le u_n(0)+16\,n^{3/2},\qquad u_n(0)\le\tfrac14(n+1)\sqrt n .
```

So $`T(n)\le 17\,n^{3/2}`$ for all $`n\ge1`$, and $`T(n)=O(n^{a})`$ holds with $`a=3/2`$.

**Theorem 3 (the order $`R^3`$ in Theorem 1 cannot be improved).** Let $`b\ge1`$ and $`R=3b`$. There is a configuration on $`Q_R`$ with 4 grains at one site $`x_1`$ and at most 3 grains at every other site, for which parallel toppling needs at least $`16b^3=\frac{16}{27}R^3`$ rounds. The number of rounds is also at least $`\frac89R^2`$ times the number of topplings at $`x_1`$.

**What is not proved.** Parts (a) and (b) of the question ask for $`T(n)-u_n(0)=o(n\ln n)`$ and $`O(n)`$. Theorem 2 does not decide them, because $`n^{3/2}`$ is larger than $`n\ln n`$. Theorem 3 shows that they cannot follow from the height bound and the size of the region alone. Any proof has to use the pattern that the single source really produces.

## 2. The toppled region (claim 1)

**Lemma 1 (reflections).** Let $`\sigma`$ be the reflection at a line $`\ell`$ of the form $`x_1=k+\frac12`$ or $`x_2=k+\frac12`$ with an integer $`k\ge0`$, or $`x_1+x_2=k`$ with an integer $`k\ge1`$. Let $`P`$ be the closed half plane of $`\ell`$ that contains the origin. Then $`u_t(x)\ge u_t(\sigma x)`$ for all $`x\in P`$ and all $`t\ge0`$.

*Proof.* Each $`\sigma`$ maps $`\mathbb Z^2`$ to itself and preserves adjacency. In every round

```math
u_{t+1}(x)=\min\Big(u_t(x)+1,\ \big\lfloor\tfrac14\big(n\delta_0(x)+\textstyle\sum_{y\sim x}u_t(y)\big)\big\rfloor\Big).\qquad(1)
```

Indeed $`x`$ holds $`n\delta_0(x)+\sum_{y\sim x}u_t(y)-4u_t(x)\ge0`$ grains after $`t`$ rounds. If this is at least 4, the second term of the minimum is at least $`u_t(x)+1`$. Otherwise it equals $`u_t(x)`$.

We use induction on $`t`$. For $`t=0`$ both sides are 0. Let the statement hold for $`t`$ and let $`x\in P`$. If $`u_t(x)\gt u_t(\sigma x)`$, then $`u_{t+1}(x)\ge u_t(x)\ge u_t(\sigma x)+1\ge u_{t+1}(\sigma x)`$. Let $`u_t(x)=u_t(\sigma x)`$. If $`x\in\ell`$ then $`\sigma x=x`$ and nothing is to show. Let $`x\notin\ell`$. Then $`\sigma x\notin P`$, so $`\sigma x\ne0`$ and $`n\delta_0(x)\ge n\delta_0(\sigma x)=0`$. The neighbours of $`\sigma x`$ are the points $`\sigma y`$ with $`y\sim x`$. If $`y\in P`$, then $`u_t(y)\ge u_t(\sigma y)`$ by the induction hypothesis. If $`y\notin P`$, then $`\ell`$ is one of the lines through half integers and $`y=\sigma x`$, because for $`x_1+x_2=k`$ a lattice point of $`P`$ outside $`\ell`$ has coordinate sum at most $`k-1`$ and its neighbours have sum at most $`k`$. In this case $`\sigma y=x`$ and $`u_t(y)=u_t(\sigma x)=u_t(x)=u_t(\sigma y)`$. So the sum in (1) for $`x`$ is at least the sum for $`\sigma x`$, and $`u_{t+1}(x)\ge u_{t+1}(\sigma x)`$. $`\square`$

**Lemma 2.** Let $`n\ge4`$ and $`R=\max\lbrace\max(|x_1|,|x_2|):x\in D\rbrace`$. Then $`D`$ contains all $`x`$ with $`|x_1|+|x_2|\le R`$, and $`4(R+1)^2\le n`$.

*Proof.* $`D`$ is not empty, because the origin topples. The avalanche is finite, as is well known (and follows from the finite box below, see the remark after the proof). $`D`$ is invariant under the symmetries of the square that fix the origin. So there is a point $`(R,y)\in D`$ with $`0\le y\le R`$. Lemma 1 for the lines $`x_2=k+\frac12`$ with $`k=y-1,\dots,0`$ gives $`(R,0)\in D`$. The reflection at $`x_1+x_2=k`$ maps $`(R,0)`$ to $`(k,k-R)`$. For $`1\le k\le R`$ the point $`(R,0)`$ is on the line or on the far side, so $`(k,k-R)\in D`$. By symmetry (for $`R=0`$ trivially) all points with $`|x_1|+|x_2|=R`$ are in $`D`$. Lemma 1 for the lines $`x_1=k+\frac12`$ and symmetry show that $`u_n`$ does not increase when $`|x_1|`$ increases. So $`D`$ contains the whole set $`A=\lbrace|x_1|+|x_2|\le R\rbrace`$.

Now let $`E(D)`$ be the set of edges of $`\mathbb Z^2`$ with at least one end in $`D`$. We show $`|E(D)|\le n`$. List all topplings in a legal sequential order. For an edge with both ends in $`D`$, let $`x`$ be the end whose last toppling comes first and $`y`$ the other end. The last toppling of $`y`$ sends a grain to $`x`$ after the last toppling of $`x`$. So at the end $`x`$ holds at least as many grains as it has edges of this kind assigned to it. For an edge with exactly one end $`y`$ in $`D`$, the other end $`x`$ never topples and has received a grain from $`y`$. So $`x`$ also holds at least one grain for each such edge. Each edge is assigned to one end, hence the total number $`n`$ of grains is at least $`|E(D)|`$.

$`E(D)`$ contains all edges that touch $`A`$. Inside $`A`$ there are $`4R^2`$ edges: the row $`x_2=j`$ of $`A`$ has $`2(R-|j|)+1`$ points and $`2(R-|j|)`$ edges, the sum over $`|j|\le R`$ is $`2R^2`$, and the columns give the same number. $`A`$ has $`2R^2+2R+1`$ points, so the sum of the degrees is $`8R^2+8R+4`$. Hence $`8R^2+8R+4-8R^2=8R+4`$ edges leave $`A`$. In total $`4R^2+8R+4=4(R+1)^2`$ edges touch $`A`$. $`\square`$

*Remark (finiteness).* If only sites of a box $`Q_L`$ topple, there are only finitely many topplings, because $`\sum_{x\in Q_L}s(x)\,(2(L+1)^2-x_1^2-x_2^2)`$ is nonnegative and each toppling lowers it by at least 4 (the weight has $`\Delta=-4`$ and is nonnegative on all neighbours of $`Q_L`$). This shows that the process cannot have infinitely many topplings inside a fixed box. Take $`L\ge\sqrt n/2`$ and suppose that in the process on $`\mathbb Z^2`$ a site of norm $`\max(|x_1|,|x_2|)=L`$ topples. Consider the first round in which this happens, and the topplings up to the end of this round. The set of sites toppled so far is finite and has largest norm $`L`$. The proof of Lemma 2 uses only Lemma 1, which holds for every $`t`$, and the edge count, which holds for every finite legal sequence. So it gives $`4(L+1)^2\le n`$, a contradiction. Hence all topplings stay in $`Q_{L-1}`$, and the avalanche is finite.

**Lemma 3.** $`u_n(0)\le\lceil n/2\rceil(R+1)\le\frac14(n+1)\sqrt n`$ for $`n\ge4`$.

*Proof.* Let $`h(x)=\lceil n/2\rceil(R+1-|x_1|)`$ on $`Q_R`$ and $`h=0`$ outside. On $`Q_R`$ the function $`\lceil n/2\rceil(R+1-|x_1|)`$ has Laplacian $`-2\lceil n/2\rceil\le-n`$ if $`x_1=0`$ and $`0`$ otherwise. It is nonnegative on the neighbours of $`Q_R`$, so replacing its values outside by 0 only lowers the Laplacian on $`Q_R`$. Hence $`n\delta_0+\Delta h\le0\le3`$ on $`Q_R`$. By Lemma 5 below $`u_n\le h`$. The second inequality follows from $`\lceil n/2\rceil\le(n+1)/2`$ and $`R+1\le\sqrt n/2`$. $`\square`$

## 3. Heights after the first pause of the origin (claim 2)

**Lemma 4.** Let $`t_1`$ be the number of rounds before the first round in which the origin does not topple. Then $`t_1\le u_n(0)`$, and after $`t`$ rounds with $`t\ge t_1`$ every site holds at most 7 grains.

*Proof.* The origin topples in each of the first $`t_1`$ rounds, so $`t_1\le u_n(0)`$. Let a site hold $`v\le7`$ grains. If $`v\le3`$ it does not topple and receives at most 4. If $`4\le v\le7`$ it loses 4 and receives at most 4. In both cases it holds at most 7 after the round. All sites other than the origin start with 0 grains, so they never hold more than 7. After $`t_1`$ rounds the origin is stable and holds at most 3, so from then on it also holds at most 7. $`\square`$

The origin may topple again after a pause. This happens for example at $`n=16`$. The proof does not need the contrary.

## 4. Few unstable sites leave few topplings (claim 3)

**Lemma 5 (least action in the box, after Fey, Levine and Peres, Lemma 2.3).** Let $`s`$ be a configuration on $`Q_R`$ and let $`h:Q_R\to\mathbb Z_{\ge0}`$, extended by 0, satisfy $`s+\Delta h\le3`$ on $`Q_R`$. Then in every legal sequence of topplings in $`Q_R`$ each site $`x`$ topples at most $`h(x)`$ times.

*Proof.* Suppose not. Consider the first toppling that makes some site $`x`$ topple more than $`h(x)`$ times. Let $`v`$ be the numbers of topplings just before it. Then $`v(x)=h(x)`$ and $`v\le h`$ on $`Q_R`$. So $`x`$ holds $`s(x)+\sum_{y\sim x}v(y)-4v(x)\le s(x)+\Delta h(x)\le3`$ grains, and cannot topple. $`\square`$

**Lemma 6 (interpolation).** Let $`Z\subset Q_R`$ have $`m\ge1`$ points. There is a function $`H:Q_{R+1}\to\mathbb Z`$ with $`0\le H\le4(R+1)\sqrt m`$ on $`Q_{R+1}`$, $`\Delta H\le0`$ on $`Q_R`$ and $`\Delta H\le-1`$ on $`Z`$.

*Proof.* Let $`d=\lceil\sqrt{m+1}\rceil-1`$. Then $`d\ge1`$, $`(d+1)^2\ge m+1`$, and $`d\lt \sqrt{m+1}`$ gives $`d^2\lt m+1`$, so $`d^2\le m`$. Choose $`m+1`$ different vectors $`p_0,\dots,p_m`$ in $`\lbrace0,\dots,d\rbrace^2`$. Let $`Z=\lbrace z_1,\dots,z_m\rbrace`$ and $`A_{ik}=p_k\cdot z_i`$, an integer matrix with $`m`$ rows and $`m+1`$ columns. Let $`c_k`$ be the minimum of $`\sum_iA_{i\pi(i)}`$ over all bijections $`\pi`$ from $`\lbrace1,\dots,m\rbrace`$ to $`\lbrace0,\dots,m\rbrace\setminus\lbrace k\rbrace`$. It is an integer. Define

```math
F(x)=\min_{0\le k\le m}(p_k\cdot x+c_k).
```

*The minimum is attained twice at every $`z_i`$.* Add a copy of row $`i`$ to $`A`$ as row $`0`$. This gives a square matrix $`A'`$. Sorting the bijections by the column $`k`$ of row $`0`$ shows that the minimal assignment value of $`A'`$ is $`\min_k(A_{ik}+c_k)=F(z_i)`$. Let $`\pi`$ be an optimal bijection for $`A'`$, with $`\pi(0)=p`$ and $`\pi(i)=q`$, $`p\ne q`$. Exchanging these two values does not change the cost, because the rows $`0`$ and $`i`$ are equal. So there are optimal bijections with $`\pi(0)=p`$ and with $`\pi(0)=q`$, and both $`k=p`$ and $`k=q`$ attain the minimum $`\min_k(A_{ik}+c_k)`$.

*Laplacian.* Let $`e\in\lbrace(1,0),(0,1)\rbrace`$. If $`k`$ attains the minimum at $`x`$, then $`F(x+e)+F(x-e)\le2(p_k\cdot x+c_k)=2F(x)`$. So $`\Delta F\le0`$ everywhere. At $`z_i`$ the two indices $`p,q`$ give, with $`\alpha=p_p\cdot e`$ and $`\beta=p_q\cdot e`$,

```math
F(z_i+e)+F(z_i-e)\le2F(z_i)+\min(\alpha,\beta)+\min(-\alpha,-\beta)=2F(z_i)-|\alpha-\beta|.
```

Summing over both $`e`$ gives $`\Delta F(z_i)\le-|p_p-p_q|_1\le-1`$, since the vectors are different integer vectors.

*Range.* Let $`x,y\in Q_{R+1}`$ and let $`k`$ attain the minimum at $`y`$. Then $`F(x)-F(y)\le p_k\cdot(x-y)\le d\,|x-y|_1\le4(R+1)d\le4(R+1)\sqrt m`$. Put $`H=F-\min_{Q_{R+1}}F`$. $`\square`$

**Lemma 7.** Let a configuration on $`Q_R`$ have at most 7 grains at each site and exactly $`m\ge1`$ unstable sites. Then each site topples at most $`16(R+1)\sqrt m`$ times until the configuration is stable.

*Proof.* Let $`Z`$ be the set of unstable sites, $`H`$ as in Lemma 6, $`h=4H`$ on $`Q_R`$ and $`h=0`$ outside. Since $`H\ge0`$ on all neighbours of $`Q_R`$, $`\Delta h\le4\Delta H`$ on $`Q_R`$. So $`s+\Delta h\le7-4=3`$ on $`Z`$ and $`s+\Delta h\le3`$ at the other sites. Apply Lemma 5. $`\square`$

## 5. Proof of Theorems 1 and 2 (claim 4)

**Theorem 1.** By the proof of Lemma 4 all heights stay at most 7. Let $`m_t`$ be the number of unstable sites after $`t`$ rounds and $`S_t`$ the number of topplings that are still to come. Then $`S_{t+1}=S_t-m_t`$, and Lemma 7 gives for $`m_t\ge1`$

```math
S_t\le(2R+1)^2\cdot16(R+1)\sqrt{m_t}=K\sqrt{m_t},\qquad K=K_R .\qquad(2)
```

($`S_0`$ is finite by Lemma 7.) So $`S_{t+1}\le S_t-S_t^2/K^2`$. While $`S_{t+1}\gt 0`$ this gives $`0\lt S_t/K^2\lt 1`$ and

```math
\frac1{S_{t+1}}\ge\frac1{S_t}\cdot\frac1{1-S_t/K^2}\ge\frac1{S_t}+\frac1{K^2}.
```

If $`S_K\gt 0`$, then $`1/S_K\gt K/K^2=1/K`$, so $`S_K\lt K`$. In every case $`S_K\le K`$. In each later round at least one site topples until the configuration is stable, so at most $`K`$ more rounds follow.

*Subsets.* Let only the sites of $`W\subset Q_R`$ topple, and let the sites of $`W`$ hold at most 7 grains. They keep at most 7 grains, as in Lemma 4. Lemma 5 holds with $`W`$ in place of $`Q_R`$ and $`h`$ extended by 0 outside $`W`$, with the same proof. Let $`Z\subset W`$ be the set of unstable sites in $`W`$, take $`H`$ from Lemma 6 for $`Z\subset Q_R`$, and put $`h=4H`$ on $`W`$ and $`h=0`$ outside $`W`$. All neighbours of $`W`$ lie in $`Q_{R+1}`$, where $`H\ge0`$. So $`\Delta h\le4\Delta H`$ on $`W`$, and $`s+\Delta h\le3`$ on $`W`$. Hence Lemma 7 holds for $`W`$, and $`S_t\le|W|\cdot16(R+1)\sqrt{m_t}\le K\sqrt{m_t}`$. The rest of the argument is unchanged. $`\square`$

**Theorem 2.** For $`n\le3`$ nothing moves, $`T(n)=u_n(0)=0`$. Let $`n\ge4`$. The origin topples at most once per round, so $`T(n)\ge u_n(0)`$. Let $`R`$ be as in Lemma 2. Sites outside $`Q_R`$ never topple, so the avalanche is the same as in the box model on $`Q_R`$. After $`t_1\le u_n(0)`$ rounds all heights are at most 7 by Lemma 4. Theorem 1, applied to this configuration, gives $`T(n)\le t_1+2K_R\le u_n(0)+2K_R`$. By Lemma 2, $`R+1\le\frac12\sqrt n`$ and $`2R+1\le\sqrt n-1\lt \sqrt n`$. So $`2K_R=32(R+1)(2R+1)^2\le16\,n^{3/2}`$. The bound on $`u_n(0)`$ is Lemma 3. Finally $`\frac14(n+1)\sqrt n\le n^{3/2}`$ for $`n\ge1`$. $`\square`$

## 6. Proof of Theorem 3 (claim 5)

Let $`1\le a\lt R`$ and $`M=[-a+1,a]^2\cap\mathbb Z^2`$, a square block with $`N=4a^2`$ sites and even side $`2a`$. It has a Hamiltonian cycle $`x_1,x_2,\dots,x_N`$ with $`x_1=(-a+1,-a+1)`$: go along the first row, then through the other $`2a-1`$ rows in alternating direction without the first column, and return along the first column. The number $`2a-1`$ is odd, so the last row ends next to the first column. Consecutive sites are neighbours, and $`x_N\sim x_1`$.

Define $`s`$ on $`Q_R`$ by $`s=3`$ outside $`M`$, $`s(x_1)=4`$, and for $`i\ge2`$

```math
s(x_i)=\ell_i:=\#\lbrace j\gt i:\ x_j\sim x_i\rbrace .
```

Since $`x_{i-1}\sim x_i`$ we have $`\ell_i\le3`$ for $`i\ge2`$. So $`x_1`$ is the only unstable site.

**Step 1 (strict order inside the block).** Let $`v(x)`$ count the topplings at $`x`$ in a legal sequence of topplings in $`Q_R`$, $`v=0`$ outside $`Q_R`$. At every moment

```math
v(y)\le v(x_1)\ \text{for all }y,\qquad v(x_1)\ge v(x_2)\ge\dots\ge v(x_N)\ge v(x_1)-1.\qquad(3)
```

*Proof.* This holds at the start. Let it hold before a toppling at $`x`$, and let $`k=v(x)+1`$. The toppling is legal exactly if $`s(x)+\sum_{y\sim x}v(y)-4(k-1)\ge4`$, that is

```math
\sum_{y\sim x}(k-v(y))\le s(x).\qquad(4)
```

*Case $`x\notin M`$.* If $`v(x)=v(x_1)`$, then $`k-v(y)\ge1`$ for all four neighbours, and (4) contradicts $`s(x)=3`$. So $`v(x)\lt v(x_1)`$ and (3) stays true.

*Case $`x=x_i`$, $`i\ge2`$.* By (3) $`v(x_1)\le v(x_N)+1\le v(x_i)+1=k`$. So all terms of (4) are at least 0. For each neighbour $`x_j`$ with $`j\gt i`$ we have $`v(x_j)\le v(x_i)=k-1`$, so its term is at least 1. There are $`\ell_i=s(x_i)`$ such neighbours. Hence (4) forces all other terms to be 0, in particular $`v(x_{i-1})=k`$. So after the toppling $`v(x_i)=k\le v(x_{i-1})\le v(x_1)`$, and $`v(x_i)\ge v(x_{i+1})`$ is clear. The last inequality of (3) can only improve.

*Case $`x=x_1`$.* All $`v(y)\le v(x_1)=k-1`$, so each of the four terms is at least 1. Since $`s(x_1)=4`$, all are equal to 1, in particular $`v(x_N)=k-1`$. After the toppling $`v(x_1)=k=v(x_N)+1`$, and the other parts of (3) are clear. $`\square`$

**Step 2 (one block site per round).** Suppose two sites $`x_i,x_j`$ of $`M`$ with $`i\lt j`$ are unstable after the same number of rounds. Toppling either one does not make the other stable, so both orders are legal. By the proof of Step 1 a toppling of $`x_j`$ needs $`v(x_{j-1})=v(x_j)+1`$. With (3) this gives $`v(x_i)\ge v(x_{j-1})=v(x_j)+1`$. If $`i\ge2`$, the toppling of $`x_i`$ needs $`v(x_{i-1})=v(x_i)+1\ge v(x_N)+2`$, which contradicts (3). If $`i=1`$, the toppling of $`x_1`$ needs $`v(x_N)=v(x_1)\ge v(x_j)+1\ge v(x_N)+1`$, a contradiction. So in each round at most one site of $`M`$ topples, and the number of rounds is at least $`\sum_{x\in M}u(x)`$, where $`u`$ is the final number of topplings.

**Step 3 (at least $`R-a`$ topplings at each block site).** For $`i=1,\dots,R-a`$ put $`r=R-i+1\ge a+1`$. We show by induction that there is a legal sequence made of $`R-a`$ waves, where wave $`i`$ topples each site of $`Q_r`$ exactly once. Before wave $`i`$ let the sites of $`Q_r`$ have their initial heights $`s`$. This is true for $`i=1`$. First topple $`x_1`$, which has 4 grains. The set $`Q_r\setminus M`$ is connected, because $`Q_r`$ contains at least one full layer around $`M`$, and it contains the neighbour $`(-a,-a+1)`$ of $`x_1`$. Its sites have 3 grains, so they can topple one after another, each after one of its neighbours has toppled. Then topple $`x_2,\dots,x_N`$ in this order. When it is the turn of $`x_i`$, all its neighbours outside $`M`$ and all $`x_j\sim x_i`$ with $`j\lt i`$ have toppled once. These are $`4-\ell_i`$ sites, because all neighbours of $`M`$ are in $`Q_r`$. So $`x_i`$ has $`\ell_i+4-\ell_i=4`$ grains and can topple. After the wave each site of $`Q_{r-1}`$ has lost 4 grains and received 4, because its four neighbours are in $`Q_r`$. So the sites of $`Q_{r-1}`$ have their initial heights again, and wave $`i+1`$ can start.

The final number of topplings $`u`$ is at least the number in any legal sequence, by Lemma 5 with $`h=u`$. So $`u\ge R-a`$ on $`M`$.

**Conclusion.** The number of rounds is at least $`(R-a)\,4a^2`$. For $`R=3b`$, $`a=2b`$ this is $`16b^3`$. Let $`U=u(x_1)`$. By (3) $`u\ge U-1`$ on $`M`$, and $`u\ge R-a\ge1`$ on $`M`$. So $`u\ge\max(U-1,1)\ge U/2`$ on $`M`$, and the number of rounds is at least $`4a^2U/2=8b^2U=\frac89R^2U`$. $`\square`$

**Consequence.** For a source of 4 grains on a stable background in a box the ratio (rounds)/(topplings of the source) is not bounded. It can be of order $`R^2`$. So the analogue of (a) is false for general stable backgrounds. For the empty background of the question it stays open.
