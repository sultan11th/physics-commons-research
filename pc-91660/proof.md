# At arbitrarily small sleep rates the comb spine is denser than the interval

## 0. Setting and result

**Graphs.** The interval has interior sites 1..n and sinks 0 and n+1. The comb has the same path as its spine, with sites $`b_1,\dots,b_n`$, and one leaf $`t_i`$ (a tooth) attached to each $`b_i`$. So $`\deg b_i=3`$ and $`\deg t_i=1`$ on the comb, and every interval site has degree 2 (edges to sinks count).

**Dynamics.** Active particles jump at rate 1 to a uniform neighbour. A particle that is alone falls asleep at rate $`\lambda\gt 0`$. An arrival wakes a sleeper. Particles in a sink disappear. Start with one active particle per site and run until nothing is active. $`T_n`$, $`B_n`$ count the sleepers on teeth and spine of the comb, $`I_n`$ those on the interval. Put

```math
s=\frac{\lambda}{1+\lambda},\qquad b(\lambda)=\liminf_n \frac{E B_n}{n},\qquad \rho(\lambda)=\liminf_n\frac{E I_n}{n},\qquad \varphi(\lambda)=\frac{\lambda(4+3\lambda)}{2(1+\lambda)} .
```

**Theorem.** Let $`\mathcal G=\{\lambda\gt 0:\ b(\lambda)\gt \rho(\lambda)\}`$. Let $`x_0=10^{-7118}`$. Then $`\mathcal G`$ meets $`[x,2^{57}x]`$ for every $`0\lt x\le x_0`$. In particular $`\mathcal G`$ contains arbitrarily small sleep rates. Moreover $`\mathcal G`$ has lower logarithmic density at least $`1/58`$ at zero, that is $`\liminf_{X\to0}\frac{1}{\log(1/X)}\int_X^1 1_{\mathcal G}(\lambda)\frac{d\lambda}\lambda\ge\frac1{58}`$.

**Corollary (answer to the question: No).** For $`\lambda\in\mathcal G`$ the three limits cannot all exist with $`\lim E T_n/n\lt \lim E B_n/n\lt \lim E I_n/n`$. If the limits of $`EB_n/n`$ and $`EI_n/n`$ exist, then $`\lim E B_n/n\gt \lim E I_n/n`$, which is the reversed inequality. The limit of $`EI_n/n`$ is known to exist (Hoffman, Johnson, Junge, arXiv:2406.01731, Theorem 1.1, for the driven-dissipative model on an interval, restated in arXiv:2605.00207, Theorem 1), so $`\liminf_n E B_n/n\gt \lim_n E I_n/n`$ for $`\lambda\in\mathcal G`$. The proof of the Theorem does not use that existence.

**Remark (teeth).** The first inequality of the question is not the one that fails. Section 7 shows $`\limsup_n E T_n/E B_n\le 1/3+o(1)`$ as $`\lambda\to0`$.

**Idea (heuristic, not used as a step of the proof).** A walker on the comb spends 3/4 of its time on the spine. Compared with the interval, the comb acts like an interval with sleep rate $`\varphi(\lambda)\approx2\lambda`$. The interval density is of order $`\sqrt\lambda`$, so the comb holds about $`\sqrt2`$ times as many sleepers, and 3/4 of them lie on the spine. The product is $`\frac34\sqrt2=1.0606\ldots\gt 1`$. This is a heuristic limit of the ratio of spine to interval as $`\lambda\to0`$, not a prediction at a fixed $`\lambda`$. The step from $`\rho(\varphi(\lambda))`$ to $`\rho(\lambda)`$ is made along a chain of sleep rates.

## 1. Stacks and the least action principle

Let $`V`$ be the finite set of nonsink sites of a connected graph with at least one edge to a sink. Each site carries a stack of independent instructions. An instruction is "sleep" with probability $`s`$ and otherwise a jump to a uniform neighbour. The state of a site is 0 (empty), $`\mathfrak s`$ (one sleeper) or $`k\ge1`$ (k active particles). Toppling a site executes its next instruction. A jump moves one particle, and if it was asleep it wakes first. The arrival at a site turns $`\mathfrak s`$ into 2 and $`k`$ into $`k+1`$. A sleep instruction turns 1 into $`\mathfrak s`$, leaves $`\mathfrak s`$ as it is, and does nothing if there are two or more particles. This is the discrete form of the dynamics, because a lone active particle sleeps before it jumps with probability $`\lambda/(1+\lambda)`$.

A toppling at $`v`$ is *acceptable* if $`v`$ holds at least one particle (asleep or active), and *legal* if $`v`$ is active. Fix a set $`R\subset V`$ of *restless* sites. A toppling at $`v`$ is *R-legal* if $`v`$ is active, or if $`v\in R`$ and $`v`$ holds a particle. A configuration is *R-stable* if no toppling is R-legal, that is, sites of $`R`$ are empty and the others are 0 or $`\mathfrak s`$. For $`R=\emptyset`$ this is ordinary stability. The odometer $`m_\alpha(v)`$ of a sequence $`\alpha`$ is the number of topplings at $`v`$.

**State rule.** After an acceptable sequence, the state of each site depends only on the initial configuration and the odometer. The number of particles is determined by the numbers of executed jumps. If it is 0 or at least 2 the state is determined. Suppose it is 1 at $`v`$. If $`v`$ was never toppled, the state is given by the initial state and the number of arrivals. If $`v`$ was toppled, consider its last instruction.
- It is a sleep. Just before it, $`v`$ held $`c\ge1`$ particles, and later $`a\ge0`$ arrived, with $`c+a=1`$. So $`c=1`$, $`a=0`$, and the state is $`\mathfrak s`$.
- It is a jump. Just after it, $`v`$ held $`c`$ particles and later $`a`$ arrived, $`c+a=1`$. If $`c=1`$ there were two particles before the jump, and the one left is active. If $`a=1`$ the arrival is active. So the state is 1.

In particular, at a site that was toppled the state does not depend on whether its initial particle was asleep or active.

**Lemma 1 (least action).** Let $`\alpha`$ be acceptable from $`\eta`$ and end in an R-stable configuration. Let $`\beta`$ be R-legal from $`\eta`$. Then $`m_\beta\le m_\alpha`$.

*Proof.* Otherwise take the first toppling of $`\beta`$ that exceeds $`m_\alpha`$. Let it be at $`v`$, and let $`\beta'`$ be the part of $`\beta`$ before it. Then $`m_{\beta'}\le m_\alpha`$ and $`m_{\beta'}(v)=m_\alpha(v)`$. So $`v`$ received after $`\beta'`$ at most as many particles as after $`\alpha`$ and sent out equally many. After $`\beta'`$ the site $`v`$ holds at least one particle. Hence after $`\alpha`$ it also holds at least one. By R-stability $`v\notin R`$, its state after $`\alpha`$ is $`\mathfrak s`$, and it holds exactly one particle after $`\alpha`$ and after $`\beta'`$, with equally many arrivals. By the state rule its state after $`\beta'`$ is also $`\mathfrak s`$. Then the toppling is not R-legal, a contradiction. $`\square`$

**Consequences.** (a) Two R-legal sequences that end R-stable have the same odometer and the same final configuration. So the final law does not depend on the order of legal topplings, and the next site may be chosen from the past. The unused instructions are then still independent of the past. (b) The number of particles lost in sinks is a nondecreasing function of the odometer. (c) Every such procedure ends almost surely, and the total number of topplings has finite mean, because it is a finite absorbing Markov chain (every particle can reach a sink from every state).

**Lemma 2 (start).** If every site holds at least one active particle and no sleeper, the final law is the same as from one active particle per site. We write $`\pi`$ for this law.

*Proof.* Topple only sites with at least two particles. All sites stay occupied by active particles. The procedure ends when every site holds exactly one, which happens almost surely, since the total number of particles above one per site can only fall by losses and each surplus particle performs a random walk until it is lost. These topplings are legal. The rest starts from one active particle per site with fresh instructions. $`\square`$

**Lemma 3 (stationarity).** Take a configuration with law $`\pi`$, add one active particle at a fixed site $`x`$ and stabilize with fresh instructions. The result has law $`\pi`$.

*Proof.* Start from one active particle per site plus one more at $`x`$. By Lemma 2 the final law is $`\pi`$. On the other hand the legal stabilizing sequence for one particle per site is also legal with the additional particle. Every site is toppled in it. By the state rule it ends in the $`\pi`$-distributed configuration with one active particle added at $`x`$ (a sleeper at $`x`$ becomes 2, an empty $`x`$ was left by a jump and becomes 1). Continue by legal topplings. $`\square`$

## 2. The comb dominates an interval with sleep rate $`\varphi(\lambda)`$

**Lemma 4.** For all $`n`$ and $`\lambda`$: $`E(T_n+B_n)(\lambda)\ge E I_n(\varphi(\lambda))`$. Also $`\frac32\lambda\lt \varphi(\lambda)\lt 2\lambda`$.

*Proof.* The second statement is $`\frac{4+3\lambda}{2(1+\lambda)}=\frac32+\frac1{2(1+\lambda)}`$. For the first, use acceptable topplings on the comb. Let $`A_i=\{b_i,t_i\}`$. First topple each $`t_i`$ until its particle jumps to $`b_i`$. Now each $`b_i`$ holds two active particles. Keep the following rule after each round: all particles of $`A_i`$ are active at $`b_i`$, or $`A_i`$ holds exactly one particle and it sleeps at $`b_i`$ or at $`t_i`$.

A round treats a column with active particles.
- *$`k\ge2`$ particles at $`b_i`$.* Topple $`b_i`$ until a particle jumps. If it jumps to $`t_i`$, topple $`t_i`$ until it jumps back (this may wake it by force, which is acceptable). Repeat until a particle leaves $`A_i`$ along the spine. It goes left or right with probability 1/2 each.
- *One active particle at $`b_i`$.* Follow it by toppling its site until it falls asleep in $`A_i`$ or leaves $`A_i`$. The probability $`p`$ of falling asleep satisfies $`p=s+\frac{1-s}3\,(s+(1-s)p)`$. So $`p=\frac{s(1+(1-s)/3)}{1-(1-s)^2/3}=\frac{\lambda(4+3\lambda)}{3(1+\lambda)^2-1}`$ and $`\frac p{1-p}=\varphi(\lambda)`$. If it leaves, it goes left or right with probability 1/2 each.
- *Arrival at a column with a sleeper.* If the sleeper is at $`b_i`$ it wakes. If it is at $`t_i`$, topple $`t_i`$ until the particle jumps to $`b_i`$. In both cases two active particles are at $`b_i`$.

The column counts with their asleep or active status therefore evolve exactly as the interval with sleep rate $`\varphi(\lambda)`$ under legal topplings, started from two active particles per site. By Lemma 2 the final number of sleepers has the law of $`I_n(\varphi(\lambda))`$. The final configuration on the comb is stable and was reached by acceptable topplings. By Lemma 1 the true odometer is not larger, so the true process loses at most as many particles. $`\square`$

## 3. A resistance product bound

Let the graph be any finite connected graph with sinks, and merge all sinks into one vertex $`\partial`$. Edges have unit resistance. $`R(y\leftrightarrow Z)`$ is the effective resistance between $`y`$ and a set $`Z`$. For simple random walk $`P_y(\text{hit } Z\text{ before returning to }y)=1/(\deg(y)R(y\leftrightarrow Z))`$.

**Lemma 5.** Let $`w=\{y_1,\dots,y_m\}`$ be a set of sites, in any order. Then

```math
P(\text{final set of sleepers}=w)\le\prod_{j=1}^m\lambda\,\deg(y_j)\,R(y_j\leftrightarrow\{y_{j-1}\}\cup\partial),
```

where for $`j=1`$ the target is $`\partial`$ alone.

*Proof.* Let $`R=V\setminus w`$ be the restless sites. On the event that the true final set is $`w`$, the true final configuration is R-stable. By Lemma 1 the R-legal stabilization has an odometer that is not larger, so it loses at most $`|V|-m`$ particles. Its final configuration lives on $`w`$ with at most one particle per site, so it is all of $`w`$, asleep. Hence $`P(\text{final}=w)\le P(\text{R-legal stabilization loses exactly }|V|-m)`$.

*First phase.* Topple sites off $`w`$ that hold a particle and sites of $`w`$ with at least two particles, until neither exists. No site of $`w`$ is ever emptied or toppled while it holds one particle. The phase ends with one active particle on each site of $`w`$ and nothing else. Exactly $`|V|-m`$ particles are then lost, so from now on no loss is allowed.

*Second phase.* For $`A\subset w`$ let $`h(A)`$ be the probability that the R-legal stabilization loses no particle when it starts with sleepers on $`A`$, one active particle on each site of $`w\setminus A`$, and nothing else. We need $`h(\emptyset)`$, and $`h(w)=1`$.

*Monotonicity.* If $`A\subset A'\subset w`$ then $`h(A)\le h(A')`$. Use the same stacks. Let $`\beta`$ be an R-legal stabilizing sequence from the $`A`$ configuration. Particle counts are the same from the $`A'`$ configuration, so $`\beta`$ is acceptable there. Each site of $`w\setminus A`$ starts active, so $`\beta`$ topples it. By the state rule $`\beta`$ ends in the same configuration from both starts. By Lemma 1 the $`A'`$ start has an odometer that is not larger, so it loses a particle only if the $`A`$ start does.

*Recursion.* Let $`y\in w\setminus A`$ and topple $`y`$. With probability $`s`$ its particle sleeps and we get $`h(A\cup\{y\})`$. Otherwise it jumps. Then $`y`$ is empty, every other site of $`w`$ holds one particle, and there is one extra particle. As long as the position $`z`$ of the extra particle is not $`y`$ and not a sink, topple $`z`$. If $`z\notin w`$ this is R-legal, and we repeat until a jump. If $`z\in w`$, then $`z`$ holds two active particles, so the toppling is legal and sleep instructions have no effect. So the position of the extra particle is a simple random walk until it returns to $`y`$ or is lost. On its return, the sites of $`A`$ that it visited are awake with one particle, and all else is as before. For any $`x\in A`$ let $`q=P_y(\text{hit }\{x\}\cup\partial\text{ before returning to }y)`$. If the walk is lost the value is $`0`$. If it visits $`x`$ the value is at most $`h(A\setminus\{x\})`$, and otherwise at most $`h(A)`$, by monotonicity. Hence

```math
h(A)\le s\,h(A\cup\{y\})+(1-s)\big[(1-q)h(A)+q\,h(A\setminus\{x\})\big].
```

*Telescoping.* Take $`A=\{y_1,\dots,y_j\}`$, $`y=y_{j+1}`$, $`x=y_j`$, $`h_j=h(\{y_1,\dots,y_j\})`$ and $`q_{j+1}`$ for $`q`$. For $`j=0`$ there is no $`x`$, the target is $`\partial`$, and we set $`h_{-1}=0`$. Since $`s/(1-s)=\lambda`$, the inequality reads

```math
h_j-h_{j-1}\le\frac{\lambda}{q_{j+1}}\,(h_{j+1}-h_j),\qquad 0\le j\le m-1 .
```

All differences are nonnegative by monotonicity. Multiply these inequalities for $`j=0,\dots,m-1`$. This gives $`h_0\le\prod_{j=1}^m(\lambda/q_j)\,(h_m-h_{m-1})\le\prod_{j=1}^m\lambda/q_j`$, and $`1/q_j=\deg(y_j)R(y_j\leftrightarrow\{y_{j-1}\}\cup\partial)`$. $`\square`$

*Relation to earlier work.* The probability $`h(\emptyset)`$ is the probability that no particle leaves a fully occupied set. Shmalo (Zenodo 25627137, Proposition 3.3) has an exact determinant formula for it, for an arbitrary finite set and jump law. A product bound of this kind also follows from that formula, applied to the walk observed on $`w`$. We do not claim Lemma 5 as a new tool. The proof above is self-contained.

**Two special cases.** The resistance is at most the length of a path to the target.
- *Interval.* Order $`w`$ from left to right, with gaps $`g_1=y_1`$ and $`g_j=y_j-y_{j-1}`$. Then $`P(\text{final}=w)\le\prod_j2\lambda g_j`$.
- *Comb.* Order $`w`$ by columns, and $`b_i`$ before $`t_i`$. Let $`c_j`$ be the column of $`y_j`$, $`g_1=c_1`$, $`g_j=c_j-c_{j-1}`$. If $`g_j\ge1`$ and $`y_j`$ is on the spine, the factor is at most $`3\lambda(g_j+1)\le6\lambda g_j`$. If $`g_j\ge1`$ and $`y_j`$ is a tooth, it is at most $`\lambda(g_j+2)\le3\lambda g_j`$. If $`g_j=0`$, then $`y_{j-1}=b_i`$, $`y_j=t_i`$, and the factor is at most $`\lambda`$. So $`P(\text{final}=w)\le\prod_j\psi(g_j)`$ with $`\psi(0)=\lambda`$ and $`\psi(g)=6\lambda g`$ for $`g\ge1`$.

## 4. Close pairs of sleepers are rare

For $`K\ge1`$ let $`J_K`$ be the number of indices $`j\ge2`$ with $`g_j\le K`$ in the final configuration of the comb (column gaps, ordered as above, gap 0 included).

**Lemma 6.** Let $`a=\log\frac1{4\lambda(1+6K(K+1))}\gt 0`$. Then $`E J_K\le\frac{\sqrt{48\lambda}\,n+\log2}{a}`$.

*Proof.* Let $`\theta=\sqrt{48\lambda}`$. The gaps of $`w`$ add up to a column number, so $`\sum_jg_j\le n`$ and $`1\le e^{\theta n}\prod_je^{-\theta g_j}`$. Given the previous sites, a gap $`g\ge1`$ leaves two choices for the next site and a gap 0 at most one. Therefore

```math
E e^{aJ_K}\le e^{\theta n}\sum_{m\ge0}\Big[\sum_{g\ge1}12\lambda g\,e^{-\theta g}+e^a\Big(\lambda+\sum_{g=1}^K12\lambda g\Big)\Big]^m .
```

Here $`\sum_{g\ge1}g e^{-\theta g}=\frac1{4\sinh^2(\theta/2)}\le\theta^{-2}`$, so the first part is at most $`12\lambda/\theta^2=1/4`$. The second part is $`e^a\lambda(1+6K(K+1))=1/4`$. So $`E e^{aJ_K}\le2e^{\theta n}`$. By Jensen's inequality $`aE J_K\le\theta n+\log2`$. $`\square`$

For fixed $`K`$ this gives $`\limsup_nE J_K/n\le\sqrt{48\lambda}/a=o(\sqrt\lambda)`$ as $`\lambda\to0`$.

## 5. Teeth against spine

**Lemma 7.** Let $`w'`$ be a set of sites of the comb that contains neither $`b=b_i`$ nor $`t=t_i`$. Let $`G`$ be the expected number of visits to $`b`$ (time 0 included) of the walk that starts at $`b`$, is killed with probability $`s`$ at each step before it jumps, and is killed in $`w'`$ and in the sinks. Then

```math
P(\text{final}=w'\cup\{t\})\le\Big(\frac{1+\lambda}{G}+\frac{1-s}3\Big)P(\text{final}=w'\cup\{b\}).
```

*Proof.* Use legal topplings, and topple $`t`$ only when no other site is active. For $`y\notin w'`$ let $`C_y`$ be the state with sleepers on $`w'`$, one active particle at $`y`$ and nothing else. Let $`N(y)`$ be the expected number of times the process is in $`C_y`$ when a toppling is made. It is finite by consequence (c).

*The tooth.* Suppose the final set is $`w'\cup\{t\}`$. The site $`t`$ starts active, so it is toppled. Consider its last toppling. Before it all other sites are stable. If the instruction were a jump, $`t`$ would be left active (then it would be toppled again) or empty (then it would have to be refilled by an arrival, which is active, and be toppled again, because it ends occupied and asleep). So the instruction is a sleep, and $`t`$ held one particle, since otherwise it would stay active. After it everything is stable, so this is the final configuration, and the state before was $`C_t`$. Conversely a sleep in $`C_t`$ ends the process in $`w'\cup\{t\}`$. So $`P(\text{final}=w'\cup\{t\})=sN(t)`$.

*The spine.* A sleep in $`C_b`$ ends the process in $`w'\cup\{b\}`$. So $`P(\text{final}=w'\cup\{b\})\ge sN(b)`$.

*Comparison.* While the process is in the class $`\{C_y\}`$ there is only one active particle, so the next toppling is forced. The active particle moves as the killed walk of the statement: a sleep ends the process, and a jump into $`w'`$ or a sink leaves the class. Let $`\alpha(z)`$ be the expected number of entrances into the class at $`C_z`$, and $`G(z,y)`$ the expected number of visits to $`y`$ of the killed walk from $`z`$. Then $`N(y)=\sum_z\alpha(z)G(z,y)`$. For $`z\ne t`$ each visit to $`t`$ comes from $`b`$, so $`G(z,t)=\frac{1-s}3G(z,b)`$. For $`z=t`$ we have $`G(t,b)=(1-s)G`$ and $`G(t,t)=1+\frac{1-s}3G(t,b)=\big(\frac1{(1-s)G}+\frac{1-s}3\big)G(t,b)`$. Since $`\frac1{1-s}=1+\lambda`$, in both cases $`G(z,t)\le\big(\frac{1+\lambda}G+\frac{1-s}3\big)G(z,b)`$. Sum over $`z`$. $`\square`$

(Since $`G\ge(1-(1-s)^2/3)^{-1}`$ from excursions to $`t`$ alone, the factor is always at most $`1+\lambda`$. This is not needed below.)

**Lemma 8.** Let $`K\ge1`$, $`2K^2\lambda\lt 1`$ and $`r_K(\lambda)=\frac13+\frac{2(1+\lambda)}{3K(1-2K^2\lambda)}`$. Then for all $`n`$

```math
E T_n\le r_K(\lambda)\,E B_n+2K+2E J_K .
```

The number $`r_K(\lambda)`$ increases with $`\lambda`$ and tends to $`\frac13+\frac2{3K}`$ as $`\lambda\to0`$.

*Proof.* Let $`K\le i\le n+1-K`$. Call the tooth $`t_i`$ isolated in the final set $`w`$ if $`t_i\in w`$ and no other element of $`w`$ lies in a column at distance less than $`K`$ from $`i`$ (so $`b_i\notin w`$). For such $`w=w'\cup\{t_i\}`$ apply Lemma 7. The walk from $`b_i`$ cannot reach $`w'`$ or a sink before it reaches the spine at distance $`K`$. So $`G\ge\gamma_K(\lambda)`$, the expected number of visits to $`b_i`$ of the walk killed with probability $`s`$ per step and at the spine sites at distance $`K`$. We show below that

```math
\gamma_K(\lambda)\ge\tfrac{3K}2(1-2K^2\lambda).\tag{2}
```

So the factor in Lemma 7 is at most $`\frac{1+\lambda}{\gamma_K(\lambda)}+\frac13\le r_K(\lambda)`$. For fixed $`i`$ the map $`w'\cup\{t_i\}\mapsto w'\cup\{b_i\}`$ is injective, so $`P(t_i\text{ isolated})\le r_K(\lambda)P(b_i\in w)`$. Sum over $`i`$. There are at most $`2K`$ other columns. A tooth in $`w`$ that is not isolated has another element of $`w`$ within column distance $`K`$, hence also a neighbour in the ordering of $`w`$ within column distance $`K`$. Each gap $`g_j\le K`$, $`j\ge2`$, accounts for at most two such elements. So there are at most $`2J_K`$ of them.

*Proof of (2).* Let $`P`$ be the jump matrix of simple random walk on the $`2K-1`$ columns at distance less than $`K`$ from $`i`$, killed at the spine sites at distance $`K`$. Write $`b=b_i`$, $`G_0=\sum_kP^k`$ and $`G_s=\sum_k(1-s)^kP^k`$, so $`\gamma_K(\lambda)=G_s(b,b)`$. First, $`G_0(b,b)=\deg(b)\cdot\frac K2=\frac{3K}2`$, since $`K/2`$ is the effective resistance of two paths of length $`K`$ in parallel (teeth carry no current). From $`I-(1-s)P=(I-P)+sP`$ we get $`G_0-G_s=s\,G_0PG_s\le s\,G_0PG_0\le s\,G_0^2`$ entrywise. Since $`G_0(z,b)\le G_0(b,b)`$, we have $`(G_0^2)(b,b)\le G_0(b,b)\sum_zG_0(b,z)`$. For $`z`$ in the column at offset $`j`$ the walk from $`z`$ hits $`b`$ with probability $`1-|j|/K`$. By reversibility $`G_0(b,z)=\frac{\deg z}3G_0(z,b)=\deg(z)\frac{K-|j|}2`$. Each column has total degree 4, so $`\sum_zG_0(b,z)=2\sum_{|j|\lt K}(K-|j|)=2K^2`$. With $`s\le\lambda`$ this gives $`\gamma_K(\lambda)\ge\frac{3K}2(1-2K^2\lambda)`$. $`\square`$

## 6. The interval density is of order $`\sqrt\lambda`$

This order is known (Asselah, Rolla, Schapira, arXiv:1907.12694, Theorem 1, for the critical density). The short proof here gives explicit constants for the quantity used here.

**Lemma 9.** $`\rho(\lambda)\ge\frac16\sqrt\lambda`$ for $`0\lt \lambda\le\frac1{100}`$, and $`\rho(\lambda)\le e\sqrt\lambda`$ for all $`\lambda\gt 0`$.

*Proof, lower bound.* Let $`r\ge1`$, let $`M`$ be a block of $`2r-1`$ consecutive interior sites with centre $`x`$, and let $`p`$ be the $`\pi`$-probability that $`M`$ holds no sleeper. Take a configuration with law $`\pi`$ and add an active particle at $`x`$. If $`M`$ was empty, follow this particle. With probability $`q_r=1-E(1-s)^\tau`$ it sleeps before it leaves $`M`$, where $`\tau`$ is the exit time of simple random walk from distance $`r`$. Then everything is stable and $`M`$ is not empty. By Lemma 3 the new configuration again has law $`\pi`$. So $`1-p\ge p\,q_r`$ and $`P_\pi(M\text{ not empty})\ge\frac{q_r}{1+q_r}`$. Here $`E(1-s)^\tau=1/\cosh(r\alpha)`$ with $`\cosh\alpha=\frac1{1-s}=1+\lambda`$, because $`\cosh(\alpha x)(1-s)^{k}`$ is a martingale along the walk. There are at least $`\frac n{2r-1}-1`$ disjoint blocks, so $`\rho(\lambda)\ge\frac1{2r-1}\cdot\frac{q_r}{1+q_r}`$.

Take $`r=\lceil1/\alpha\rceil`$. Then $`r\alpha\ge1`$, $`q_r\ge1-1/\cosh1`$ and $`\frac{q_r}{1+q_r}\ge0.2602`$. Also $`2r-1\le\frac2\alpha+1`$. From $`\cosh\alpha-1=2\sinh^2(\alpha/2)=\lambda`$ we get $`\alpha=2\,\mathrm{arsinh}\sqrt{\lambda/2}\ge\sqrt{2\lambda}\,(1-\lambda/12)`$, by $`\mathrm{arsinh}\,u\ge u-u^3/6`$. So for $`\lambda\le\frac1{100}`$ we have $`\sqrt\lambda(2r-1)\le\frac{\sqrt2}{1-1/1200}+\frac1{10}\lt 1.5155`$, and $`0.2602/1.5155\gt \frac16`$.

*Upper bound.* Let $`\theta=2e\sqrt\lambda`$. As in Lemma 6, with the interval case of Lemma 5,

```math
E e^{2I_n}\le e^{\theta n}\sum_{m\ge0}\Big(e^2\sum_{g\ge1}2\lambda g e^{-\theta g}\Big)^m\le e^{\theta n}\sum_{m\ge0}\Big(\frac{2e^2\lambda}{\theta^2}\Big)^m=2e^{\theta n}.
```

By Jensen's inequality $`2E I_n\le2e\sqrt\lambda\,n+\log2`$. $`\square`$

## 7. Proof of the Theorem

**One step.** Put $`f(\lambda)=\rho(\lambda)/\sqrt\lambda`$. *Claim: with $`\lambda_0=10^{-7100}`$,*

```math
\frac{b(\lambda)}{\sqrt\lambda}\ge1.05\,f(\varphi(\lambda))\qquad\text{for }0\lt \lambda\le\lambda_0. \tag{1}
```

Fix $`K=100`$. By Lemmas 4 and 8, $`E I_n(\varphi(\lambda))\le(1+r_K(\lambda))E B_n(\lambda)+2K+2E J_K`$. Divide by $`n`$ and let $`n\to\infty`$. By Lemma 6,

```math
\rho(\varphi(\lambda))\le(1+r_K(\lambda))\,b(\lambda)+\delta(\lambda),\qquad\delta(\lambda)=\frac{2\sqrt{48\lambda}}{a},
```

with $`a=\log\frac1{4\lambda(1+6K(K+1))}`$, which is positive for $`\lambda\le\lambda_0`$. By Lemma 9 and $`\varphi(\lambda)\gt \lambda`$ we have $`\rho(\varphi(\lambda))\ge\frac16\sqrt\lambda`$, so $`\delta(\lambda)/\rho(\varphi(\lambda))\le12\sqrt{48}/a`$. Hence

```math
\frac{b(\lambda)}{\sqrt\lambda}\ge f(\varphi(\lambda))\sqrt{\frac{\varphi(\lambda)}\lambda}\cdot\frac{1-12\sqrt{48}/a}{1+r_K(\lambda)} .
```

The factor after $`f`$ is decreasing in $`\lambda`$: $`\varphi(\lambda)/\lambda=\frac32+\frac1{2(1+\lambda)}`$ decreases, $`a`$ decreases, and $`r_K(\lambda)`$ increases. So for $`\lambda\le\lambda_0`$ it is at least its value at $`\lambda_0`$. There $`a\gt 16335`$, and interval arithmetic gives a value above $`1.05001`$ (claim 1 of `verify.py`). This proves (1). As $`\lambda\to0`$ the factor tends to $`\sqrt2/(\frac43+\frac1{150})=1.0553\ldots`$, so $`\lambda_0`$ has to be tiny only because $`a`$ grows like $`\log(1/\lambda)`$.

**Chain.** Let $`0\lt x\le x_0=10^{-7118}`$. Then $`2^{57}x\le\lambda_0`$, because $`2^{57}\lt 1.45\cdot10^{17}`$. Put $`x_i=\varphi^i(x)`$ (iterates). By $`\lambda\lt \varphi(\lambda)\lt 2\lambda`$ we have $`x\le x_i\le2^ix`$, so $`x_i\le\lambda_0`$ for $`i\le57`$ and $`x_{58}\le2\lambda_0\le\frac1{100}`$. Suppose $`b(x_i)\le\rho(x_i)`$ for all $`0\le i\le57`$. Then (1) gives $`f(x_i)\ge1.05f(x_{i+1})`$ for these $`i`$, so with Lemma 9

```math
e\ge f(x)\ge1.05^{58}f(x_{58})\ge\frac{1.05^{58}}6\gt \frac{16.9}6\gt e,
```

a contradiction. So some $`x_i`$ with $`0\le i\le57`$ lies in $`\mathcal G`$, and $`x_i\in[x,2^{57}x]`$. This is the first statement.

**Logarithmic density.** For each $`n`$ the means $`E B_n`$, $`E I_n`$ are rational functions of $`\lambda`$, so $`\mathcal G`$ is a Borel set. We have $`\frac{d\log\varphi(\lambda)}{d\log\lambda}=1-\frac\lambda{(4+3\lambda)(1+\lambda)}\in[1-\frac\lambda4,1]`$. Let $`\delta\in(0,1)`$. Since $`\varphi(\lambda)\ge\frac32\lambda`$, the points of a chain that ends at $`u`$ have sum at most $`3u`$. So there is $`x_1\le x_0`$ such that along every chain below $`2^{58}x_1`$ the map $`x\mapsto u=\varphi^i(x)`$ satisfies $`1\le\frac{d\log x}{d\log u}\le1+\delta`$, and such that $`\log(\varphi(\lambda)/\lambda)\ge(1-\delta)\log2`$ for $`\lambda\le x_1`$. For $`X\lt x_1`$ let $`I_j=[\varphi^j(X),\varphi^{j+1}(X))`$. These intervals are consecutive, and $`\varphi^i`$ maps $`I_j`$ onto $`I_{j+i}`$. If $`I_j\subset(0,x_1]`$, the first statement of the Theorem (in the form just proved) gives $`\sum_{i=0}^{57}1_{\mathcal G}(\varphi^i(x))\ge1`$ on $`I_j`$. Integrate against $`dx/x`$ and change variables:

```math
(1-\delta)\log2\le\int_{I_j}\sum_{i=0}^{57}1_{\mathcal G}(\varphi^i(x))\frac{dx}x\le(1+\delta)\int_{I_j\cup\dots\cup I_{j+57}}1_{\mathcal G}(u)\frac{du}u .
```

The union has logarithmic length at most $`58\log2`$. Split $`[X,x_1]`$ into such groups of 58 intervals, up to a remainder of bounded logarithmic length. This gives lower logarithmic density at least $`\frac{1-\delta}{58(1+\delta)}`$, and $`\delta`$ is arbitrary. $`\square`$

**Teeth.** By (1) and Lemma 9, $`b(\lambda)\ge\frac{1.05}6\sqrt\lambda`$ for $`\lambda\le\lambda_0`$. So Lemmas 6 and 8 give, for every fixed $`K`$, $`\limsup_n\frac{E T_n}{E B_n}\le r_K(\lambda)+\frac{2\sqrt{48\lambda}/a}{b(\lambda)}\to\frac13+\frac2{3K}`$ as $`\lambda\to0`$. Hence $`\limsup_nE T_n/E B_n\le\frac13+o(1)`$, and the teeth are sparser than the spine at small sleep rates.

## 8. What the proof does not give

- It names no single explicit $`\lambda`$. The set $`\mathcal G`$ is located only up to the factor $`2^{57}`$, and only below $`2^{57}x_0\lt 10^{-7100}`$. This range is astronomically small because of the logarithm in Lemma 6. Sleep rates that can be simulated, such as 0.001, are far above it, and the proof says nothing about them.
- It does not show that every small $`\lambda`$ belongs to $`\mathcal G`$. By (1) this would follow from $`\rho(\varphi(\lambda))/\rho(\lambda)\to\sqrt2`$, for instance from convergence of $`\rho(\lambda)/\sqrt\lambda`$ as $`\lambda\to0`$.
- Existence of the comb limits is not proved. It is not needed for the negative answer.
