# Survival of coalescing walkers on Z among a small density of consumable traps

## 1. Model and result

Each site of $`\mathbb Z`$ independently starts with a walker $`A`$ (probability $`p`$) or a stationary trap $`B`$ (probability $`q=1-p`$). Clusters of walkers jump at total rate one, to the left or right neighbour with probability 1/2 each. Clusters that meet merge and keep all labels. A cluster that enters a trap disappears together with the trap, and the site becomes empty. This is the model of the question, which is the case $`\lambda_A=1`$, $`\lambda_B=0`$, $`M=\infty`$, $`N=0`$ on $`\mathbb Z`$ of Ahn, Junge, Lyu, Reeves, Richey and Sivakoff (arXiv 2305.19333).

Fixed constants, used everywhere:

- $`k=2^{25}`$, $`r=243`$, $`s=9`$, $`c=96^3=884736`$, $`q_0=10^{-27}`$.
- $`T_n=k^{2n}`$ and $`x_n=rk^n`$ for $`n\ge 0`$.

Note that $`rk=3^5\cdot 2^{25}=96^5`$, so $`c=(rk)^{3/5}`$, and $`k^{3/5}=2^{15}`$.

**Theorem.** Let $`0\lt q\le q_0`$ and $`p=1-q`$.

1. The label that starts at 0 (given an $`A`$ at 0) is ever annihilated with probability at most $`1.6\cdot10^{14}q\le 1.6\cdot10^{-13}`$. So its survival probability up to time $`t`$ is at least $`1-1.6\cdot 10^{-13}`$ for every $`t`$, and it is never annihilated with at least this probability.
2. In the system on $`\{1,2,\dots\}`$, the probability that no cluster has entered site 0 by time $`t`$ is at most $`884736\,t^{-3/10}`$ for all $`t\gt 0`$. A trap of the full system is still present at time $`t`$ with probability at most $`884736^2\,t^{-3/5}`$, so every trap is consumed almost surely.

For every $`q\in(0,1)`$ the annihilation probability in part 1 is at least $`0.116\,q`$. So for $`q\le q_0`$ it is of exact order $`q`$.

**Corollary.** The answer to the question is yes. The critical density $`p_c`$ of Theorem 1 of arXiv 2305.19333 satisfies $`p_c\le 1-10^{-27}\lt 1`$ for $`\mathbb Z`$, $`\lambda_B=0`$, $`M=\infty`$, $`N=0`$. Indeed that theorem gives annihilation with probability one for every $`p\lt p_c`$, and part 1 excludes this for every $`p\in[1-10^{-27},1)`$.

The value $`10^{-27}`$ is not optimised and has no practical size. It serves only to show that some $`p\lt 1`$ works. Simulations by others put $`p_c`$ far below $`1-10^{-27}`$. Those in Figure 1 of arXiv 2305.19333 suggest $`p_c\in(0.6,0.8)`$.

**Idea.** Let $`h`$ be the probability that a point is not reached from one side. A trap survives only if it is reached from neither side, which costs $`h^2`$. The induction over time scales shows that $`h`$ decays faster than $`t^{-1/4}`$. Then $`h^2`$ is summable over the length scale, a trap kills a bounded mean number of labels, and mass transport gives a killed fraction of order $`q`$.

## 2. Construction, order, separation

**Graphical construction.** Every site $`x`$ carries an independent Poisson clock of rate one. At each ring an arrow points from $`x`$ to $`x-1`$ or $`x+1`$, with probability 1/2 each. The state of a site is $`-1`$ (trap), $`0`$ (empty) or $`1`$ (cluster). We also allow *sinks*, sites in a permanent state $`-\infty`$. An arrow $`x\to y`$ acts only if the state of $`x`$ is 1. Then the state of $`x`$ becomes 0 and the state $`u`$ of $`y`$ becomes $`\min(1,u+1)`$, where a sink stays a sink. Labels at $`x`$ move along the arrow. They merge with the labels at $`y`$ if $`y`$ held a cluster, and they are annihilated if $`y`$ was a trap or a sink. We say that a cluster *enters* or *reaches* $`y`$ at that time.

Different clusters use clocks of different sites, and each cluster waits an exponential time of rate one at each site. So this is the stated model.

*The construction of the source paper.* In arXiv 2305.19333 (Section 1.1) each particle has its own path, its own exponential clock and a uniform bravery. After a merger the cluster follows the path of the braver particle, and the other path is never used again. In a finite system the paths and clocks are memoryless, so in both constructions the labelled clusters form the same Markov jump process: every cluster jumps at rate one to a uniform neighbour, independently of the past, and the reactions are the same. So the two constructions have the same law. For the infinite system the lifetime of the label at 0 is approximated by finite systems in both cases, by the silent sites below for the present construction, and by the fact quoted in the proof of Lemma 5 of that paper for the other one. So the annihilation probability in Theorem 1 of that paper is the one bounded here.

*Infinite systems.* Fix $`t`$. Almost surely there are infinitely many sites on each side of 0 whose clock does not ring in $`[0,t]`$. Such a site never sends anything out. So the sites strictly between two consecutive such sites evolve up to time $`t`$ on their own, with finitely many arrows, and the state of the silent sites is then determined by the arrivals. The system up to time $`t`$ is therefore well defined for all integers $`t`$ simultaneously, and every statement below that is proved by going through the arrows one by one holds for infinite systems too.

*Paths.* For a site $`x`$ let $`Y^x`$ be the path that starts at $`x`$ and always follows the next arrow at its current site. It ignores all states. By the memoryless property $`Y^x`$ is a simple random walk in continuous time with rate one. The label that starts at $`x`$ follows $`Y^x`$ until it is annihilated.

**Lemma 1 (order).** Let $`\eta_0\le\eta_0'`$ sitewise, with the convention that $`-\infty`$ is the smallest state, and use the same arrows. Then $`\eta_t\le\eta'_t`$ for all $`t`$. In particular, turning sites into sinks lowers the states of all sites, and an entrance into a site $`z`$ in the lower system at time $`t`$ is also an entrance into $`z`$ at time $`t`$ in the higher system.

*Proof.* Consider one arrow $`x\to y`$ and assume $`\eta\le\eta'`$ before it. If $`\eta(x)=1`$ then $`\eta'(x)=1`$. Both sources become 0, and the targets are changed by the nondecreasing map $`u\mapsto\min(1,u+1)`$ with $`-\infty\mapsto-\infty`$. If $`\eta(x)\lt 1`$ and $`\eta'(x)=1`$, then $`\eta`$ does not change, $`\eta'(x)`$ becomes $`0\ge\eta(x)`$, and $`\eta'(y)`$ does not decrease. If both are below 1 nothing happens. The last sentence holds because an entrance along $`x\to z`$ needs exactly that $`x`$ has state 1. $`\square`$

**Lemma 2 (separation).** Let $`y`$ start as a trap. The trap is present at time $`t`$ if and only if no cluster enters $`y`$ by time $`t`$ in either of the two systems obtained by placing a sink at $`y`$ and keeping only the left side, or only the right side. These two systems use disjoint sets of sites, so they are independent of each other and of the initial state of $`y`$.

*Proof.* Until the first entrance into $`y`$, site $`y`$ sends nothing out, so both sides evolve exactly as with a sink at $`y`$. The trap is present as long as there was no entrance. $`\square`$

**Definition.** For an integer $`d\ge1`$ and $`t\ge0`$ let $`h(d,t)`$ be the probability that no cluster enters 0 by time $`t`$ in the system with initially random sites $`1,\dots,d-1`$ and sinks at $`0`$ and $`d`$. Let $`h(\infty,t)`$ be the same for sites $`1,2,\dots`$ and one sink at 0. By reflection the same numbers describe the left side. For $`y\ge1`$ let $`g_y(t)`$ be the probability that no cluster enters $`0`$ or $`y`$ by time $`t`$ in the system with random sites $`1,\dots,y-1`$ and sinks at $`0`$ and $`y`$.

**Lemma 3.** (a) $`h(1,t)=1`$, $`h(d,t)`$ is nonincreasing in $`t`$ and in $`d`$, and $`h(\infty,t)\le h(d,t)`$. (b) $`g_1=1`$ and $`g_y(t)\le h(\lfloor y/2\rfloor,t)^2`$ for $`y\ge2`$.

*Proof.* (a) With $`d=1`$ there are no walkers. Monotonicity in $`t`$ is clear. A sink at $`d`$ lowers the system, so by Lemma 1 an entrance into 0 with the sink at $`d`$ gives an entrance without it. (b) Put a sink at $`m=\lfloor y/2\rfloor\ge1`$. If neither end is entered in the original system, then by Lemma 1 neither end is entered in the lowered one. There the two parts are independent, with probabilities $`h(m,t)`$ and $`h(y-m,t)\le h(m,t)`$. $`\square`$

## 3. Random walk estimates

Let $`S`$ be the rate-one simple random walk from 0 and $`\bar S_t=\max_{v\le t}S_v`$.

**Lemma 4.** For $`t\gt 0`$ and integers $`z\ge1`$, $`i\ge 1`$:

(a) $`P(S \text{ does not visit } -z \text{ by time } t)\le 2z\sqrt{\pi/(8t)}`$.

(b) $`\sum_{i\ge1}P(\bar S_t\ge i)\le\sqrt t`$.

(c) $`P(\bar S_t\ge i)\le e^{-i^2/(4t)}+e^{-i/2}`$.

*Proof.* Steps are $`\pm1`$, so level $`i`$ is hit exactly, and the reflection principle gives $`P(\bar S_t\ge i)=P(S_t\ge i)+P(S_t\ge i+1)`$.

(a) By symmetry the probability is $`1-P(S_t\ge z)-P(S_t\ge z+1)=P(-z\le S_t\le z-1)`$. This is a sum of $`2z`$ point probabilities. The characteristic function $`e^{-t(1-\cos\theta)}`$ is positive, so each is at most $`P(S_t=0)=\frac1{2\pi}\int_{-\pi}^{\pi}e^{-t(1-\cos\theta)}d\theta`$. Since $`1-\cos\theta\ge2\theta^2/\pi^2`$ on $`[-\pi,\pi]`$, this is at most $`\frac1{2\pi}\sqrt{\pi^3/(2t)}=\sqrt{\pi/(8t)}`$.

(b) The sum is at most $`2\sum_{i\ge1}P(S_t\ge i)=2E[S_t^+]=E|S_t|\le(E S_t^2)^{1/2}=\sqrt t`$.

(c) For $`\theta\gt 0`$ Doob's inequality for the martingale $`e^{\theta S_v-v(\cosh\theta-1)}`$ gives $`P(\bar S_t\ge i)\le e^{-\theta i+t(\cosh\theta-1)}`$. For $`\theta\le1`$ the power series gives $`\cosh\theta-1\le\theta^2(\cosh1-1)\le 0.55\,\theta^2`$. If $`i\le2t`$ take $`\theta=i/(2t)`$. The exponent is at most $`-i^2/(2t)+i^2/(4t)=-i^2/(4t)`$. If $`i\gt 2t`$ take $`\theta=1`$. The exponent is at most $`-i+0.55\,t\le-i/2`$. $`\square`$

For integers $`l\ge1`$ put $`u(l)=\dfrac{l^2}{16\log(l+1)}`$. Since $`16\log2\gt 1`$ we have $`u(l)\le l^2`$.

**Lemma 5.** (a) $`R:=\sum_{l\ge1}\sum_{x\ge l}P(\bar S_{u(l)}\ge x)\le4.2`$. (b) $`M:=\sum_{l\ge1}u(l)^{-3/5}\le101`$. (c) For every integer $`B\ge2`$, $`(16\log B)^{3/10}(B-1)^{-1/5}\le3.4`$.

*Proof.* (a) Use Lemma 4(c). For $`x\ge l`$ we have $`x^2/(4u(l))=4x^2\log(l+1)/l^2\ge4x\log(l+1)/l`$. The first terms are bounded by a geometric series with sum $`(l+1)^{-4}/(1-e^{-a})`$, where $`a=4\log(l+1)/l`$. Since $`1/(1-e^{-a})\le1+1/a\le1+l/(4\log2)\le l+1`$, the sum is at most $`(l+1)^{-3}`$. Summing over $`l`$ gives at most $`\sum_{m\ge2}m^{-3}\le\frac18+\int_2^\infty v^{-3}dv=\frac14`$. The second terms give $`\sum_l e^{-l/2}/(1-e^{-1/2})=e^{-1/2}/(1-e^{-1/2})^2=Y/(Y-1)^2`$ with $`Y=e^{1/2}\gt 1.648`$. This is decreasing in $`Y`$, so it is at most $`1.648/0.648^2\lt 3.93`$. The total is below $`4.2`$.

(b) From $`\log v\le v/e`$ with $`v=w^{1/6}`$ we get $`\log w\le(6/e)w^{1/6}`$ for $`w\ge1`$. With $`96/e\lt 35.33`$ this gives $`16\log(l+1)\le35.33\,(l+1)^{1/6}`$. So $`u(l)^{-3/5}\le35.33^{3/5}(l+1)^{1/10}l^{-6/5}\le35.33^{3/5}2^{1/10}l^{-11/10}`$. Also $`\sum_l l^{-11/10}\le1+10=11`$. Finally $`11\cdot35.33^{3/5}\cdot2^{1/10}\le101`$, because $`(101/11)^{10}\ge2\cdot35.33^6`$.

(c) In the same way the left side is at most $`35.33^{3/10}B^{1/20}(B/2)^{-1/5}\le35.33^{3/10}2^{1/5}\le3.4`$, because $`3.4^{10}\ge4\cdot35.33^3`$. $`\square`$

## 4. The induction

**Proposition 6.** Let $`q\le q_0`$. For every $`n\ge0`$ the following holds.

$`(H_n)`$: $`\quad h(x_n,T_n)\le k^{-3n/5}=2^{-15n}`$.

$`(H_0)`$ is trivial. In the rest of this section assume $`(H_0),\dots,(H_n)`$ and prove $`(H_{n+1})`$.

**Lemma 7.** Assume $`(H_0),\dots,(H_n)`$. For all $`d\ge1`$ and $`t\gt 0`$, $`h(d,t)\le c\,\min(t,d^2,T_n)^{-3/10}`$.

*Proof.* Let $`m=\min(t,d^2,T_n)`$. If $`m\lt r^2`$ then $`c\,m^{-3/10}\ge(rk)^{3/5}r^{-3/5}\ge1`$. If $`m\ge r^2`$ let $`j\ge0`$ be the largest integer with $`r^2k^{2j}\le m`$. Then $`T_j\le m\le T_n`$, so $`j\le n`$. Also $`T_j\le t`$ and $`x_j=rk^j\le\sqrt m\le d`$. By Lemma 3(a) and $`(H_j)`$, $`h(d,t)\le h(x_j,T_j)\le k^{-3j/5}`$. Since $`r^2k^{2j+2}\gt m`$, we have $`k^{-j}\lt rk\,m^{-1/2}`$, and so $`k^{-3j/5}\le(rk)^{3/5}m^{-3/10}`$. $`\square`$

We use twice that $`\min(a,b)^{-\beta}\le a^{-\beta}+b^{-\beta}`$ for $`a,b,\beta\gt 0`$.

**Lemma 8 (a box keeps a cluster).** Assume $`(H_0),\dots,(H_n)`$ and $`q\le q_0`$. Let $`B=sk^n=9k^n`$. In the system with random sites $`1,\dots,B-1`$ and sinks at $`0`$ and $`B`$, some cluster is present at time $`T_n`$ with probability at least 1/2.

*Proof.* Write $`T=T_n=k^{2n}`$. Let $`L`$ be the number of labels present at time $`T`$. The initial number has mean $`p(B-1)`$. Every label is present, or has been lost in a sink, or has been annihilated by a trap.

*Loss in the sinks.* A label from distance $`i`$ to the right end that is lost there has a path $`Y`$ that moves $`i`$ steps to the right by time $`T`$. By Lemma 4(b) the expected number is at most $`\sqrt T=k^n`$. With the left end the total is at most $`2k^n\le\frac{2}{s-1}(B-1)=\frac14(B-1)`$.

*Loss in traps.* Let $`z`$ start as a trap (probability $`q`$), with distances $`d_1=z`$ and $`d_2=B-z`$ to the ends. Let $`\Sigma_z`$ be the number of labels it annihilates by time $`T`$, and consider the event that the killing cluster comes from the right with $`\Sigma_z\ge l`$. Until then $`z`$ is a trap, so all labels in this cluster started at distinct sites among $`z+1,\dots,B-1`$. Hence $`l\le d_2-1`$, and at least one label of the cluster started at $`z+x`$ with $`x\ge l`$. Let $`\tau\le T`$ be the killing time.

- If $`\tau\le u(l)`$, then the path $`Y^{z+x}`$ for some $`x\ge l`$ makes a move of $`x`$ steps to the left by time $`u(l)`$. The probability is at most $`\sum_{x\ge l}P(\bar S_{u(l)}\ge x)`$.
- If $`\tau\gt u(l)`$, then $`u(l)\lt T`$ and by Lemma 2 $`z`$ is entered from neither side by time $`u(l)`$. By Lemma 2 this has conditional probability $`h(d_1,u(l))\,h(d_2,u(l))`$. Lemma 7 applies with $`u(l)\lt T_n`$. Since $`u(l)\le l^2\lt d_2^2`$, the second factor is at most $`c\,u(l)^{-3/10}`$. The first is at most $`c\,(u(l)^{-3/10}+d_1^{-3/5})`$.

Sum over $`l`$ from 1 to $`d_2-1`$, then over $`z`$ from $`1`$ to $`B-1`$. The part from the right is at most

```math
(B-1)R+c^2(B-1)M+c^2\sum_{l=1}^{B-1}u(l)^{-3/10}\sum_{d_1=1}^{B-1}d_1^{-3/5}.
```

For $`l\le B-1`$ we have $`u(l)^{-3/10}\le(16\log B)^{3/10}l^{-3/5}`$. Also $`\sum_{l\le B-1}l^{-3/5}\le\frac52(B-1)^{2/5}`$. By Lemma 5(c) the last term is at most $`c^2\cdot\frac{25}4(16\log B)^{3/10}(B-1)^{4/5}\le c^2\cdot3.4\cdot\frac{25}4(B-1)`$. The left side gives the same bound. So the expected number of labels lost in traps is at most $`\alpha(B-1)`$ with $`\alpha=2q\,[4.2+c^2(101+21.25)]`$. For $`q\le10^{-27}`$ this is below $`2\cdot10^{-13}`$.

*Conclusion.* $`E[L]\ge(1-q-\frac14-\alpha)(B-1)\ge\frac12(B-1)`$. Since $`L\le B-1`$, $`P(L\ge1)\ge E[L]/(B-1)\ge\frac12`$. $`\square`$

**Proof of $`(H_{n+1})`$.** Write $`T=T_n`$, $`T'=T_{n+1}=k^2T`$, $`X=x_n=rk^n`$, $`X'=x_{n+1}=kX`$. Consider the system $`\eta`$ on $`(0,X')`$ with sinks at $`0`$ and $`X'`$. Let $`F`$ be the event that 0 is not entered by time $`T'`$, so $`P(F)=h(X',T')`$. Let $`U`$ be the event that 0 is not entered by time $`T`$ when an additional sink is placed at $`X`$. By Lemma 1, $`F\subset U`$. By $`(H_n)`$, $`P(U)\le k^{-3n/5}`$. The event $`U`$ depends only on the sites $`1,\dots,X-1`$ and their clocks.

*Step 1. A trap at some $`y\lt X`$ is present at time $`T`$.* On $`F`$, by Lemma 2, site $`y`$ starts as a trap, the system on $`(0,y)`$ enters neither $`0`$ nor $`y`$ by time $`T`$, and the system on $`(y,X')`$ does not enter $`y`$ by time $`T`$. These are independent, so the probability is at most $`q\,g_y(T)\,h(X'-y,T)`$. Since $`X'-y\ge X'-X=rk^n(k-1)\ge\sqrt T`$, Lemma 7 gives $`h(X'-y,T)\le cT^{-3/10}=c\,k^{-3n/5}`$. By Lemma 3(b) and Lemma 7, $`g_1\le1`$ and $`g_y(T)\le c^2(T^{-3/5}+\lfloor y/2\rfloor^{-6/5})`$ for $`y\ge2`$. Each value of $`\lfloor y/2\rfloor`$ occurs at most twice, $`\sum_i i^{-6/5}\le6`$, and $`XT^{-3/5}=rk^{-n/5}\le r`$. So $`\sum_{y\lt X}g_y(T)\le1+c^2(12+r)`$. The total contribution of Step 1 is at most $`k^{-3n/5}I_1`$ with $`I_1=qc\,(1+c^2(12+r))`$.

*Step 2. A trap at some $`y`$ with $`X\le y\lt X'`$ is present at time $`T`$.* For $`y=X`$ the event $`F`$ and Lemma 2 imply $`U`$ and that $`X`$ starts as a trap. The probability is at most $`qP(U)`$. For $`y\gt X`$, by Lemmas 1 and 2, the event implies $`U`$, that $`y`$ starts as a trap, that the system on $`(X,y)`$ with sinks at both ends does not enter $`y`$ by time $`T`$, and that the system on $`(y,X')`$ does not enter $`y`$ by time $`T`$. These four events are independent. So the probability is at most $`qP(U)h(y-X,T)h(X'-y,T)`$. Let $`D=X'-X`$. Then

```math
\sum_{i=1}^{D-1}h(i,T)h(D-i,T)\le2\sum_{1\le i\le D/2}h(i,T)\,h(D-i,T).
```

For $`i\le D/2`$ we have $`D-i\ge D/2=rk^n(k-1)/2\ge\sqrt T`$, so $`h(D-i,T)\le cT^{-3/10}`$. Moreover $`\sum_{i\le D/2}h(i,T)\le c\,(\frac D2T^{-3/10}+\frac52(\frac D2)^{2/5})`$. With $`D/2\le\frac12rk\,k^n`$ and $`T=k^{2n}`$ the double sum is at most

```math
2c^2\Big(\tfrac{rk}2k^{-n/5}+\tfrac52(\tfrac{rk}2)^{2/5}k^{-n/5}\Big)\le c^2\,(rk+5\,(rk)^{2/5})=c^2(96^5+5\cdot96^2).
```

The total contribution of Step 2 is at most $`k^{-3n/5}I_2`$ with $`I_2=q\,(1+c^2(96^5+5\cdot96^2))`$.

*Step 3. No cluster in $`(X,2X)`$ at time $`T`$.* Since $`r=27s`$, the interval from $`X`$ to $`2X`$ splits into 27 intervals of length $`B=sk^n`$. Put sinks at $`X+jB`$ for $`0\le j\le27`$. Note $`2X\le X'`$. By Lemma 1 a cluster in one of these boxes at time $`T`$ in the lowered system gives state 1 at the same site for $`\eta`$. The boxes are independent of each other and of $`U`$. By Lemma 8 the probability that $`U`$ holds and $`\eta`$ has no cluster in $`(X,2X)`$ at time $`T`$ is at most $`P(U)2^{-27}`$. Put $`I_3=2^{-27}`$.

*Step 4. The remaining case.* Now $`U`$ holds, and at time $`T`$ no trap is present in $`(0,X')`$ and some cluster is at a site $`z\in(X,2X)`$. This is determined by the states and arrows up to time $`T`$. From time $`T`$ on, follow the arrows from $`z`$. This gives a simple random walk $`W`$ that is independent of the past. There are no traps in $`(0,X')`$ after time $`T`$, because traps are never created. So the site $`W`$ has state 1 as long as $`W`$ stays in $`(0,X')`$, whatever merges with it. If $`W`$ hits 0 before $`X'`$ and within time $`T'-T`$, then a cluster enters 0 by time $`T'`$ and $`F`$ fails. So given this case, $`F`$ has probability at most

```math
P(W\text{ hits }X'\text{ before }0)+P(W\text{ does not visit }0\text{ within time }T'-T)\le\frac{2X}{X'}+4X\sqrt{\frac{\pi}{8(T'-T)}}.
```

Here the first term is $`z/X'\le2X/X'=2/k`$, and the second uses Lemma 4(a) and $`z\le2X`$. Since $`X=rk^n`$ and $`T'-T=k^{2n}(k^2-1)`$, the second term equals $`\sqrt{2\pi}\,r/\sqrt{k^2-1}\le2.508\,r/k`$. The last bound follows from $`\pi\lt 22/7`$ and $`2.508^2\ge\frac{44}7\cdot\frac{k^2}{k^2-1}`$. The contribution of Step 4 is at most $`P(U)I_4`$ with $`I_4=(2+2.508\,r)/k`$.

*Sum.* The four cases cover $`F`$. So $`h(X',T')\le k^{-3n/5}(I_1+I_2+I_3+I_4)`$. For $`q\le10^{-27}`$ the terms are at most

| term | $`I_1`$ | $`I_2`$ | $`I_3`$ | $`I_4`$ |
|---|---|---|---|---|
| upper bound | $`1.78\cdot10^{-7}`$ | $`6.39\cdot10^{-6}`$ | $`7.46\cdot10^{-9}`$ | $`1.83\cdot10^{-5}`$ |

The sum is below $`2.49\cdot10^{-5}\lt 2^{-15}=k^{-3/5}`$, because $`2^{-15}\gt 3.05\cdot10^{-5}`$. This is $`(H_{n+1})`$. All constants are independent of $`n`$, so Proposition 6 follows by induction. $`\square`$

*Where the budget goes.* Almost all of the sum comes from $`I_2`$ (the double sum of Step 2) and $`I_4`$ (the walk of Step 4). The box estimate (Lemma 8) has a large margin in $`q`$. The program evaluates the sums of Step 1, Step 2 and Lemma 8 directly from the bound of Lemma 7, for $`n\le4`$ and for boxes of up to 4500 sites, and compares them with the bounds above. This is a numerical test of the summations and not a part of the proof.

## 5. End of the proof

**Part 2 of the Theorem.** By Proposition 6, Lemma 7 holds for every $`n`$. Let $`n\to\infty`$ and $`d\to\infty`$ and use $`h(\infty,t)\le h(d,t)`$. This gives $`h(\infty,t)\le c\,t^{-3/10}`$ for all $`t\gt 0`$. By Lemma 2 a trap is present at time $`t`$ with conditional probability $`h(\infty,t)^2\le c^2t^{-3/5}`$, which tends to 0.

**Labels killed by one trap.** Let 0 start as a trap and let $`\Sigma`$ be the number of labels it ever annihilates. Repeat the argument of Lemma 8 on $`\mathbb Z`$, without sinks and without a time limit. If the killing cluster comes from the right, $`\Sigma\ge l`$ and the killing time is at most $`u(l)`$, then some path from a site $`x\ge l`$ moves $`x`$ steps to the left by time $`u(l)`$. If the killing time is larger, then 0 is entered from neither side by time $`u(l)`$, with probability $`h(\infty,u(l))^2\le c^2u(l)^{-3/5}`$. Summing over $`l\ge1`$ and both sides,

```math
E[\Sigma\mid\text{trap at }0]\le2(R+c^2M)\le2(4.2+101\,c^2)\lt 1.5812\cdot10^{14}.
```

**Mass transport.** Let $`f(y-x)`$ be the probability that $`x`$ starts with a walker, $`y`$ starts with a trap, and this trap annihilates the label from $`x`$. It depends only on $`y-x`$ by translation invariance. So

```math
P(\text{0 starts with a walker whose label is annihilated})=\sum_yf(y)=\sum_xf(0-x)=q\,E[\Sigma\mid\text{trap at }0].
```

(This is the mass transport used in Lemmas 6 and 7 of arXiv 2305.19333.) Dividing by $`p\ge1-10^{-27}`$ gives the bound $`1.6\cdot10^{14}q`$ of part 1. At $`q\le10^{-27}`$ it is at most $`1.6\cdot10^{-13}`$. The label is present at time $`t`$ unless it was annihilated by time $`t`$, so the bound is uniform in $`t`$. $`\square`$

**Lower bound.** Let 0 start with a walker, and let $`q\in(0,1)`$ be arbitrary. Suppose that site 1 starts as a trap, the clock of 0 rings in $`[0,1]`$ and its first arrow points to 1, and the clock of 2 does not ring in $`[0,1]`$. Site 1 can be entered only from 0 or 2. So the trap at 1 is present until the first ring at 0. The label from 0 is still at 0 then, and it is annihilated. The conditional probability is $`q\cdot\frac12(1-e^{-1})\cdot e^{-1}\gt 0.116\,q`$. $`\square`$

## 6. What is used and what stays open

- Used: independent starting states at all sites, stationary traps, merging clusters that keep rate one, nearest-neighbour steps on $`\mathbb Z`$. The proof is self-contained. Only the Corollary on $`p_c`$ quotes Theorem 1 of arXiv 2305.19333.
- Not addressed: the value of $`p_c`$, dimensions $`d\ge2`$, and moving traps ($`\lambda_B\gt 0`$) in Question 4 of that paper.
