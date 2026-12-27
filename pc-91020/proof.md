# Majority recall does not force escape

## 1. Statement

The model is the one of the question. $`X_1`$ is a fair sign. The sets $`A_n\subseteq\{1,\dots,n\}`$ are deterministic with $`|A_n|=k_n=\max(1,\lfloor cn\rfloor)`$. With $`\mathcal F_n=\sigma(X_1,\dots,X_n)`$ the step $`X_{n+1}=\pm1`$ has $`\mathbb E[X_{n+1}\mid\mathcal F_n]=(a/k_n)\sum_{i\in A_n}X_i`$. Put $`S_n=\sum_{i\le n}X_i`$. The admissible range is $`1/2\lt c\lt 3/4`$ and $`a_*(c)\lt a\lt 1`$ with $`a_*(c)=(1+\sqrt{1-c})/2`$.

For $`0\lt h\lt 1-c`$ let

```math
g=\frac{ah}{c},\qquad q'=\frac{1-h-c}{1-h}\in(0,1).
```

Condition (H) for $`(c,a,h)`$ is

```math
(q')^{\,g}\gt \frac{1-2h}{1-h}. \tag{H}
```

The right side is positive because $`h\lt 1-c\lt 1/2`$. Taking logarithms, (H) is the same as

```math
a\lt A(c,h):=\frac ch\cdot\frac{\log\frac{1-h}{1-2h}}{\log\frac{1-h}{1-h-c}} ,\qquad A(c):=\sup_{0\lt h\lt 1-c}A(c,h).
```

**Theorem 1.** Let $`1/2\lt c\lt 3/4`$ and $`a_*(c)\lt a\lt A(c)`$. There is a deterministic array $`(A_n)`$ with $`|A_n|=\max(1,\lfloor cn\rfloor)`$ for every $`n`$ such that

(i) with positive probability $`S_n=0`$ for infinitely many $`n`$, and

(ii) with positive probability $`S_n\to+\infty`$.

So for this array the probability of infinitely many returns lies strictly between 0 and 1.

**Corollary 2 (one explicit pair).** $`c=5001/10000`$, $`a=43/50`$ is admissible and satisfies (H) with $`h=623/1250=0.4984`$. So the answer to the question is no.

**Corollary 3 (every $`a`$).** Let $`(1+\sqrt{1/2})/2\le a\lt 1`$ and $`0\lt c-\tfrac12\le\tfrac12\,4^{-1/(1-a)}`$. Then $`(c,a)`$ is admissible and (H) holds with $`h=\tfrac12-2(c-\tfrac12)`$. So for every such $`a`$ escape for all arrays fails when $`c`$ is close enough to $`1/2`$.

The set of pairs in Theorem 1 is open in the admissible range, because $`A`$ is a supremum of continuous functions.

*Proof of Corollary 2.* $`(2a-1)^2=0.5184\gt 0.4999=1-c`$, so $`a\gt a_*(c)`$. Here $`1-h=0.5016`$, $`1-h-c=0.0015`$ and $`1-2h=0.0032`$. So $`q'=5/1672`$ and $`(1-2h)/(1-h)=4/627=\frac{32}{15}q'`$. Condition (H) becomes $`(1672/5)^{1-g}\gt 32/15`$. Now $`g=214312/250050\lt 6/7`$, because $`7\cdot214312=1500184\lt 1500300=6\cdot250050`$. Hence $`(1672/5)^{1-g}\gt (1672/5)^{1/7}`$. Finally $`(32/15)^7\lt 202\lt 334\lt 1672/5`$. $`\square`$

*Proof of Corollary 3.* Put $`\epsilon=c-1/2`$ and $`h=1/2-2\epsilon`$. Since $`1/(1-a)\gt 6`$ we have $`\epsilon\lt 4^{-6}`$, so $`0\lt h`$ and $`c\lt 3/4`$. Also $`h\lt 1/2-\epsilon=1-c`$. The function $`a_*`$ is decreasing, so $`a\ge a_*(1/2)\gt a_*(c)`$. Here $`1-h=\frac12+2\epsilon`$, $`1-h-c=\epsilon`$ and $`1-2h=4\epsilon`$. So $`(1-2h)/(1-h)=4q'`$ and $`q'\lt 2\epsilon\le4^{-1/(1-a)}`$. Since $`h\lt c`$ we have $`g\lt a`$, hence $`(q')^{1-g}\lt (q')^{1-a}\lt 1/4`$. This is (H). $`\square`$

The rest of the text proves Theorem 1. Fix $`(c,a)`$ as in the theorem and $`h`$ with (H).

## 2. Idea

Time slots are split into *heavy* slots of density $`h`$ and *dust* slots of density $`1-h\gt c`$. A dust step samples only the most recent dust steps. So dust is an autonomous walk, and its natural size grows like $`n^\theta`$. A heavy step samples all of one chosen heavy lane, and fills the mask up with recent dust. The own growth of a heavy lane is $`n^g`$. Condition (H) says exactly $`g\gt \theta`$.

One heavy lane $`H`$ is permanent. In phases of type C the heavy steps extend $`H`$. In phases of type B lane $`H`$ is frozen, and the heavy steps start a new lane $`P`$ from nothing. The lane $`P`$ is seeded by the dust filler, so it takes the sign of the dust. When $`H`$ is negative and the dust is positive, $`S`$ is positive at the end of each phase B and negative at the end of each phase C. The dust filler also contaminates $`H`$. This contamination is summable, because the phases can be chosen so long that $`H`$ is much larger than the dust whenever $`H`$ is active.

Two lanes with deterministic switching were used for $`3/8\le c\lt 1/2`$ by Zhang and Cui (Sections 8 and 9 of their notes). There each lane samples only itself, which is impossible for $`c\gt 1/2`$. Here only the dust is pure.

## 3. Exponents

Let $`c'=c/(1-h)=1-q'`$ and $`b'=a/c'=a(1-h)/c`$. Define $`F(x)=b'(1-(q')^x)`$ for $`x\ge0`$.

**Lemma 1.** $`F(x)=x`$ has exactly one positive root $`\theta`$. It satisfies $`1/2\lt \theta\lt g\lt 1`$. Moreover $`F(x)\gt x`$ on $`(0,\theta)`$, $`F(x)\lt x`$ on $`(\theta,\infty)`$, and $`F'(\theta)=b'(q')^\theta\log(1/q')\lt 1`$.

*Proof.* $`F`$ is strictly concave with $`F(0)=0`$ and is bounded. Since $`c'\gt c`$ we have $`a\gt a_*(c)\gt a_*(c')=(1+\sqrt{q'})/2`$. Therefore $`F(1/2)=\frac{a}{1-q'}(1-\sqrt{q'})=\frac a{1+\sqrt{q'}}\gt \frac12`$. By strict concavity there is exactly one positive root $`\theta`$, it exceeds $`1/2`$, and the sign statements hold. Strict concavity also gives $`F'(\theta)\lt F(\theta)/\theta=1`$. Next, $`F(g)\lt g`$ reads $`(1-h)(1-(q')^g)\lt h`$, that is $`(q')^g\gt 1-\frac h{1-h}=\frac{1-2h}{1-h}`$. This is (H). So $`g\gt \theta`$. Finally $`h\lt 1-c\lt c`$ gives $`g\lt a\lt 1`$. $`\square`$

Fix numbers $`d,v,\gamma`$ with

```math
\tfrac12\lt d\lt \theta\lt v\lt g,\qquad 0\lt \gamma\lt d-\tfrac12,\qquad b'(q')^d\,\frac{(q')^{-\gamma}-1}{\gamma}\lt 1. \tag{1}
```

This is possible. As $`\gamma\to0`$ the last left side tends to $`b'(q')^d\log(1/q')`$, which is below 1 for $`d`$ close to $`\theta`$ by Lemma 1.

**Convention.** $`C\ge1`$ and $`c_1,c_2,\dots\gt 0`$ denote constants that depend only on $`c,a,h,d,v,\gamma`$. They never depend on $`\varepsilon`$, $`T`$, $`R_k`$, $`N`$, a phase number or a time. $`C`$ may change from line to line. "$`N`$ large" means larger than a bound that may depend on $`\varepsilon`$ and $`\delta`$. No lower bound on $`N`$ depends on $`T`$ or on the $`R_k`$.

## 4. The array

Time $`i`$ is **heavy** if $`\lfloor hi\rfloor\gt \lfloor h(i-1)\rfloor`$, otherwise it is a **dust** time. Up to time $`n`$ there are $`\lfloor hn\rfloor`$ heavy times and $`m(n)=n-\lfloor hn\rfloor`$ dust times. Let $`N`$ be a large integer. For $`n\lt N`$ put $`A_n=\{1,\dots,k_n\}`$. The times after $`N`$ are divided into consecutive phases

```math
C_0=(N,s_1],\quad B_1=(s_1,e_1],\quad C_1=(e_1,s_2],\quad B_2=(s_2,e_2],\ \dots
```

with deterministic ends that are fixed in Section 7. Lane $`H`$ consists of the heavy times in $`[1,N]`$ and in all phases $`C_k`$. Lane $`P^{(k)}`$ consists of the heavy times in $`B_k`$. For $`n\ge N`$ the mask $`A_n`$, used by step $`n+1`$, is as follows.

* If $`n+1`$ is a dust time, $`A_n`$ is the set of the $`k_n`$ most recent dust times in $`[1,n]`$.
* If $`n+1`$ is heavy and lies in a phase $`C_k`$, $`A_n`$ is all of $`H\cap[1,n]`$ together with the most recent $`f_n=k_n-|H\cap[1,n]|`$ dust times in $`[1,n]`$.
* If $`n+1`$ is heavy and lies in $`B_k`$, $`A_n`$ is all of $`P^{(k)}\cap[1,n]`$ together with the most recent $`f_n=k_n-|P^{(k)}\cap[1,n]|`$ dust times in $`[1,n]`$.

**Lemma 2.** For $`N`$ large these sets exist and $`|A_n|=k_n`$ for all $`n`$. At every heavy step after $`N`$ we have $`c_1\,m(n)\le f_n\le k_n\le m(n)`$.

*Proof.* $`m(n)-k_n\ge(1-h-c)n\to\infty`$, since $`m(n)\ge(1-h)n`$ and $`k_n\le cn`$. A heavy lane has at most $`\lfloor hn\rfloor`$ elements up to time $`n`$, so $`f_n\ge cn-1-hn`$. Here $`h\lt 1-c\lt c`$. $`\square`$

No sign $`X_i`$ enters the definition of the array. Phase ends are computed from the deterministic normalizers of Sections 5 and 6.

## 5. The dust lane

Number the dust times by $`l=1,2,\dots`$. Let $`D_l`$ be the sum of the first $`l`$ dust signs. Let $`L=m(N)`$ and let $`\kappa_l`$ be the size of the window used by dust step $`l+1`$, for $`l\ge L`$. The $`l`$-th dust time is $`l/(1-h)+O(1)`$, so $`\kappa_l=c'l+O(1)`$, and $`l-\kappa_l=q'l+O(1)`$. The $`O(1)`$ do not depend on $`N`$. The recursion is

```math
D_{l+1}=D_l+\frac a{\kappa_l}(D_l-D_{l-\kappa_l})+\xi,\qquad l\ge L ,
```

where $`\xi=\xi_{(l+1)}`$ is the martingale difference $`X_i-\mathbb E[X_i\mid\mathcal F_{i-1}]`$ at the $`(l+1)`$-st dust time $`i`$. Always $`|\xi|\le2`$ and $`\mathbb E[\xi^2\mid\mathcal F_{i-1}]\le1`$. Define the deterministic normalizer by $`Z_l=l`$ for $`l\le L`$ and

```math
Z_{l+1}=Z_l+\frac a{\kappa_l}(Z_l-Z_{l-\kappa_l}),\qquad l\ge L.
```

**Lemma 3 (growth).** For $`N`$ large and all $`l\ge m\ge1`$, $`Z_l/Z_m\ge(l/m)^d`$. For all $`l\ge m\ge L`$, $`Z_l/Z_m\le C(l/m)^v`$. In particular $`Z_l\ge l^d`$.

*Proof.* Let $`\lambda_l=l(Z_{l+1}/Z_l-1)`$. For $`l\lt L`$ we have $`\lambda_l=1`$. For $`l\ge L`$,

```math
\lambda_l=\frac{al}{\kappa_l}\Bigl(1-\frac{Z_{l-\kappa_l}}{Z_l}\Bigr). \tag{2}
```

*Lower bound.* We show $`\lambda_l\ge d`$ for all $`l`$ by induction. If it holds below $`l`$, then $`Z_l/Z_m\ge\prod_{j=m}^{l-1}(1+d/j)\ge(l/m)^d`$ for $`m\le l`$, since $`1+d/j\ge(1+1/j)^d`$. So by (2) $`\lambda_l\ge\frac{al}{\kappa_l}\bigl(1-(1-\kappa_l/l)^d\bigr)`$. The right side tends to $`F(d)\gt d`$ as $`l\to\infty`$, so it exceeds $`d`$ for all $`l\ge L`$ when $`N`$ is large. The product bound then holds for all $`l\ge m\ge 1`$. With $`m=1`$ it gives $`Z_l\ge l^d`$.

*Upper bound.* Let $`v_0=\max(1,b')+1`$ and $`v_{i+1}=F(v_i)+\eta`$. For $`\eta=0`$ this sequence decreases to $`\theta`$, because $`F`$ is increasing and $`F(x)\lt x`$ beyond $`\theta`$. So there is an $`I`$ with $`v_I\lt v`$ for $`\eta=0`$, and by continuity also for some $`\eta\gt 0`$, which we fix. Let $`L_0'=L`$ and $`L_{i+1}'=\lceil(2/q')L_i'\rceil`$. We claim $`\lambda_l\le v_i`$ for $`l\ge L_i'`$ and $`i\le I`$. For $`i=0`$ this follows from (2), since $`al/\kappa_l\to b'`$. If it holds for $`i`$ and $`l\ge L_{i+1}'`$, then $`l-\kappa_l\ge q'l/2\ge L_i'`$ for $`N`$ large. Since $`\sum_{j=m}^{l-1}1/j\le\log(l/m)+1/m`$, we get $`Z_l/Z_{l-\kappa_l}\le\exp(v_i/(l-\kappa_l))\,(l/(l-\kappa_l))^{v_i}`$. By (2) $`\lambda_l\le F(v_i)+o(1)\le v_{i+1}`$. This proves the claim. So $`\lambda_l\le v`$ for $`l\ge CL`$, and $`\lambda_l\le v_0`$ for $`L\le l\le CL`$. The product of $`1+\lambda_j/j`$ gives the bound. $`\square`$

**The prefix of the dust.** Let $`0\lt \varepsilon\lt 1/4`$. Choose the first $`L`$ dust signs greedily: sign $`l`$ is $`+1`$ if $`D_{l-1}\le\varepsilon l`$ and $`-1`$ otherwise. By induction $`|D_l-\varepsilon l|\le1`$ for $`l\le L`$. Indeed $`D_{l-1}-\varepsilon l\in[-1-\varepsilon,1-\varepsilon]`$. If it is at most 0, adding 1 gives a value in $`[-\varepsilon,1]`$. If it is positive, subtracting 1 gives a value in $`(-1,-\varepsilon]`$.

**Lemma 4 (the dust ratio stays near $`\varepsilon`$).** Let $`M_l=D_l/Z_l`$. For every $`\delta\gt 0`$ the event

```math
E_1=\{|M_l-\varepsilon|\le\delta\ \text{for all}\ l\ge q'L/2\}
```

has conditional probability tending to 1 as $`N\to\infty`$, given any sign prefix up to time $`N`$ whose dust part is the one above.

*Proof.* For $`q'L/2\le l\le L`$ we have $`|M_l-\varepsilon|\le1/l\le2/(q'L)`$. For $`l\ge L`$ put $`\Delta_l=M_{l+1}-M_l`$. The two recursions and $`D_l=M_lZ_l`$ give the exact identity

```math
\Delta_l=\rho_l\,(M_l-M_{l-\kappa_l})+\frac{\xi_{(l+1)}}{Z_{l+1}},\qquad \rho_l=\frac{a\,Z_{l-\kappa_l}}{\kappa_l\,Z_{l+1}}. \tag{3}
```

Indeed $`Z_{l+1}\Delta_l-\xi_{(l+1)}=D_l+\frac a{\kappa_l}(D_l-D_{l-\kappa_l})-M_lZ_{l+1}=\frac a{\kappa_l}(M_l-M_{l-\kappa_l})Z_{l-\kappa_l}`$.
Write $`K(l,j)=\rho_l\mathbf 1\{l-\kappa_l\le j\lt l\}`$. Then for $`l\ge L`$

```math
\Delta_l=\sum_{L\le j\lt l}K(l,j)\Delta_j+u_l+\frac{\xi_{(l+1)}}{Z_{l+1}},\qquad u_l=\rho_l(M_L-M_{l-\kappa_l})\mathbf 1\{l-\kappa_l\lt L\}.
```

*Column sums.* By Lemma 3 $`\rho_l\le\frac a{\kappa_l}(1-\kappa_l/l)^d=(b'(q')^d+o(1))/l`$. A pair with $`l-\kappa_l\le j\lt l`$ has $`j\lt l\le(j+C)/q'`$. Hence as $`j\to\infty`$

```math
\sum_{l\gt j}K(l,j)(l/j)^\gamma\le(1+o(1))\,b'(q')^d\int_1^{1/q'}x^{\gamma-1}dx=(1+o(1))\,b'(q')^d\,\frac{(q')^{-\gamma}-1}\gamma .
```

By (1) there is a constant $`\kappa^*\lt 1`$ such that the left side is at most $`\kappa^*`$ for all $`j\ge L`$, when $`N`$ is large.

*Responses.* Let $`G(l,i)`$ solve $`G(i,i)=1`$ and $`G(l,i)=\sum_{i\le j\lt l}K(l,j)G(j,i)`$ for $`l\gt i\ge L`$. All values are nonnegative. Multiply by $`(l/i)^\gamma=(l/j)^\gamma(j/i)^\gamma`$ and sum over $`l\le l_1`$. The partial sum $`\Sigma`$ of $`(l/i)^\gamma G(l,i)`$ satisfies $`\Sigma\le1+\kappa^*\Sigma`$, so $`\sum_{l\ge i}(l/i)^\gamma G(l,i)\le1/(1-\kappa^*)`$. Let $`\Phi_i(n)=\sum_{l=i}^{n-1}G(l,i)`$ and $`\Phi_i(\infty)`$ its limit. Then

```math
0\le\Phi_i(n)\le\Phi_i(\infty)\le C,\qquad \Phi_i(\infty)-\Phi_i(n)\le C(i/n)^\gamma\quad(i\le n).
```

By linearity, for $`n\ge L`$,

```math
M_n-M_L=\sum_{i=L}^{n-1}\Phi_i(n)\Bigl(u_i+\frac{\xi_{(i+1)}}{Z_{i+1}}\Bigr).
```

*The part from $`u`$.* If $`l-\kappa_l\lt L\le l`$ then $`l-\kappa_l\ge q'L/2`$ for $`N`$ large, so $`|M_L-M_{l-\kappa_l}|\le4/(q'L)`$, and $`l\le CL`$. With $`\rho_l\le C/l`$ this gives $`\sum|u_l|\le C/L`$. The contribution to $`M_n-M_L`$ is at most $`C/L`$.

*The noise.* Split $`\Phi_i(n)=\Phi_i(\infty)-(\Phi_i(\infty)-\Phi_i(n))`$. The first part gives a martingale in $`n`$, and its variance is at most $`C\sum_{i\ge L}i^{-2d}\le CL^{1-2d}`$. By Doob's inequality it exceeds $`\delta/4`$ in modulus at some $`n`$ with probability at most $`C\delta^{-2}L^{1-2d}\to0`$. The second part is, for fixed $`n`$, a sum of martingale differences bounded by $`C(i/n)^\gamma i^{-d}`$. Since $`2\gamma-2d\lt -1`$, the sum of the squares of these bounds is at most $`Cn^{-2\gamma}`$. By the Azuma-Hoeffding inequality it exceeds $`\delta/4`$ in modulus with probability at most $`2\exp(-\delta^2n^{2\gamma}/C)`$. The sum over $`n\ge L`$ tends to 0 as $`L\to\infty`$. For $`N`$ large all remaining terms are below $`\delta/2`$. $`\square`$

From now on we index by time: $`D(n)=D_{m(n)}`$ and $`Z(n)=Z_{m(n)}`$. Since $`(1-h)n\le m(n)\le(1-h)n+1`$, Lemma 3 gives for $`n\ge m\ge N`$

```math
C^{-1}(n/m)^d\le Z(n)/Z(m)\le C(n/m)^v,\qquad Z(n)\ge c_2n^d. \tag{4}
```

**Lemma 5 (filler).** There are $`c_3\in(0,1)`$ and, for given $`\varepsilon`$, the choice $`\delta=c_3\varepsilon/4`$, such that on $`E_1`$ the following holds. At every heavy step $`n+1\gt N`$ the sum $`F_n`$ of the $`f_n`$ most recent dust signs satisfies

```math
\tfrac{c_3}2\,\varepsilon\,Z(n)\le F_n\le2\varepsilon Z(n).
```

*Proof.* Let $`l=m(n)`$ and $`j=l-f_n`$. By Lemma 2 $`j\ge l-k_n\ge q'l/2\ge q'L/2`$ for $`N`$ large, so $`E_1`$ controls $`M_l`$ and $`M_j`$. Also $`j\le(1-c_1)l`$, so $`Z_j\le(1-c_1)^dZ_l=(1-c_3)Z_l`$, which defines $`c_3`$. Then $`F_n=M_lZ_l-M_jZ_j\ge\varepsilon(Z_l-Z_j)-2\delta Z_l\ge(c_3\varepsilon-2\delta)Z_l`$. For the upper bound, $`\delta\lt \varepsilon`$ gives $`M_j\gt 0`$, and $`F_n\le M_lZ_l\le2\varepsilon Z_l`$. $`\square`$

On $`E_1`$ we also have $`0\lt D(n)\le2\varepsilon Z(n)`$ for $`n\ge N`$.

## 6. The heavy lanes

Let $`V(s,n)=\prod(1+a/k_{i-1})`$ over the heavy times $`i\in(s,n]`$. Since $`k_{i-1}=ci+O(1)`$ and the number of heavy times in $`[1,i]`$ is $`hi+O(1)`$, summation by parts gives $`\sum a/k_{i-1}=g\log(n/s)+O(1/s)`$ over the same times. The squares contribute $`O(1/s)`$. So for $`n\ge s\ge N`$

```math
C^{-1}(n/s)^g\le V(s,n)\le C(n/s)^g. \tag{5}
```

**Lane $`H`$.** Let $`H(n)`$ be the sum of the signs in $`H\cap[1,n]`$. Let $`W(N)=\lfloor hN\rfloor`$. Let $`W(i)=W(i-1)(1+a/k_{i-1})`$ at heavy times $`i`$ in phases $`C_k`$, and let $`W`$ stay constant otherwise. The mask contains all of $`H`$, so at these times

```math
H(i)=H(i-1)\Bigl(1+\frac a{k_{i-1}}\Bigr)+\frac a{k_{i-1}}F_{i-1}+\xi_i .
```

Dividing by $`W(i)`$ and summing,

```math
\frac{H(n)}{W(n)}=\frac{H(N)}{W(N)}+\sum_i\frac{a}{k_{i-1}}\frac{F_{i-1}}{W(i)}+\sum_i\frac{\xi_i}{W(i)}, \tag{6}
```

where both sums run over heavy times $`i\in(N,n]`$ in phases of type C.

**Lane $`P^{(k)}`$.** Write $`s=s_k`$ and let $`P^{(k)}(n)`$ be the lane sum for $`n\in[s,e_k]`$, with $`P^{(k)}(s)=0`$. In the same way

```math
\frac{P^{(k)}(n)}{V(s,n)}=\sum_i\frac{a}{k_{i-1}}\frac{F_{i-1}}{V(s,i)}+\sum_i\frac{\xi_i}{V(s,i)}, \tag{7}
```

over heavy $`i\in(s,n]`$. On $`E_1`$ all terms of the first sum are nonnegative. For $`n\ge2s`$ the heavy times in $`(s,2s]`$ alone give, by Lemma 5, (5) and monotonicity of $`Z`$, at least $`c_4\varepsilon Z(s)`$, with a constant $`c_4\gt 0`$. After time $`e_k`$ the lane is frozen. We write $`P^{(k)}=P^{(k)}(e_k)`$ for its final value.

## 7. Choice of the constants and of the phase ends

**Order of the choices.** First $`\varepsilon`$, then $`\delta=c_3\varepsilon/4`$ and $`T=\max(1,4/(c_4\varepsilon))`$, then the numbers $`R_k`$, and $`N`$ last.

**Rule for $`e_k`$.** $`e_k`$ is the first $`n\ge2s_k`$ with $`V(s_k,n)\,Z(s_k)\ge T\,W(s_k)`$. It is finite by (5).

**Rule for $`s_k`$.** $`s_k`$ is the first $`n\gt e_{k-1}`$ (with $`e_0=N`$) such that $`W(n)\ge R_kZ(n)`$ and $`W(n)\ge8\sum_{i\lt k}e_i`$. It is finite, because during an endless phase of type C we would have $`W(n)/Z(n)\ge C^{-1}(n/e_{k-1})^{g-v}W(e_{k-1})/Z(e_{k-1})\to\infty`$ by (4) and (5), and also $`W(n)\to\infty`$.

These rules use only deterministic quantities. They do not look at the signs.

**Dust against $`H`$ at the end of $`B_k`$.** Let $`R=W(s_k)/Z(s_k)\ge R_k\ge1`$. By minimality of $`e_k`$ and (5), $`(e_k/s_k)^g\le CTR`$. During $`B_k`$ the normalizer $`W`$ is constant. By (4)

```math
\frac{Z(e_k)}{W(e_k)}\le C\,\frac{Z(s_k)}{W(s_k)}\Bigl(\frac{e_k}{s_k}\Bigr)^v\le C\,T^{v/g}R^{-(1-v/g)}.
```

We choose $`R_k\ge8`$ so large, depending on $`T`$, $`\varepsilon`$ and $`k`$ only, that

```math
\frac{Z(e_k)}{W(e_k)}\le2^{-k}\qquad(k\ge1), \tag{8}
```

and also $`R_k\ge C_1\varepsilon`$ with the constant $`C_1`$ that appears in Section 9.

**Total contamination of $`H`$.** In phase $`C_k`$, starting at $`e_k`$, (4) and (5) give for $`i\gt e_k`$

```math
\frac{Z(i)}{W(i)}\le C\,\frac{Z(e_k)}{W(e_k)}\Bigl(\frac i{e_k}\Bigr)^{-(g-v)}.
```

On $`E_1`$ the first sum in (6), restricted to this phase, is therefore between 0 and

```math
C\varepsilon\,\frac{Z(e_k)}{W(e_k)}\sum_{i\gt e_k}\frac1i\Bigl(\frac i{e_k}\Bigr)^{-(g-v)}\le C\varepsilon\,\frac{Z(e_k)}{W(e_k)} .
```

For $`k=0`$ we have $`Z(N)/W(N)=m(N)/\lfloor hN\rfloor\le C`$. With (8) the sum over all $`k\ge0`$ is at most $`C_2\varepsilon`$, with $`C_2`$ independent of $`\varepsilon`$. **We choose $`\varepsilon=\min(1/8,\,1/(4C_2))`$.** There is no circle here, since $`C_2`$ uses only the values $`2^{-k}`$ in (8) and not the size of $`T`$ or $`R_k`$. So on $`E_1`$ the first sum in (6) lies in $`[0,1/4]`$ for all $`n`$.

**Noise in $`H`$.** By (8) and the previous bound $`Z(i)\le CW(i)`$ at all heavy $`i\gt N`$ in phases of type C. So $`W(i)\ge c_5i^d`$ there, and the variance of the martingale in (6) is at most $`C\sum_{i\gt N}i^{-2d}\le CN^{1-2d}`$. By Doob's inequality the event

```math
E_2=\Bigl\{\ \Bigl|\sum_i\xi_i/W(i)\Bigr|\le\tfrac14\ \text{for all}\ n\ge N\Bigr\}
```

has probability tending to 1 as $`N\to\infty`$.

**Noise in the lanes $`P^{(k)}`$.** Let $`E_3`$ be the event that for all $`k\ge1`$ and all $`n\in[s_k,e_k]`$ the second sum in (7) has modulus at most $`\frac12c_4\varepsilon Z(s_k)`$. The differences are bounded by $`2/V(s_k,i)`$, and $`\sum_{i\gt s}4V(s,i)^{-2}\le C\sum_{i\gt s}(i/s)^{-2g}\le Cs`$, because $`2g\gt 1`$. The maximal form of the Azuma-Hoeffding inequality and $`Z(s)\ge c_2s^d`$ bound the probability of failure for given $`k`$ by $`2\exp(-c_6\varepsilon^2s_k^{2d-1})`$. Since $`e_k\ge2s_k`$, we have $`s_k\ge2^{k-1}N`$. The sum over $`k`$ tends to 0 as $`N\to\infty`$.

All three estimates hold conditionally on any sign prefix up to time $`N`$ with the dust part of Section 5, because they use only martingale differences after time $`N`$. **We now fix $`N`$** so large that $`\mathbb P(E_1\cap E_2\cap E_3\mid\text{prefix})\ge1/2`$ for each of the two prefixes used below. The array is now completely fixed.

On $`E:=E_1\cap E_2\cap E_3`$ we have by (7), for every $`k`$,

```math
P^{(k)}(n)\ge\tfrac12c_4\varepsilon Z(s_k)V(s_k,n)\gt 0\quad(2s_k\le n\le e_k),\qquad P^{(k)}(n)\ge-\tfrac12c_4\varepsilon Z(s_k)V(s_k,n)\quad(s_k\le n\le2s_k). \tag{9}
```

In particular every final value satisfies $`0\lt P^{(k)}\le e_k`$. The upper bound is trivial, since the lane has at most $`e_k`$ elements.

## 8. Infinitely many returns

Take the prefix in which the dust is as in Section 5 and every heavy sign up to $`N`$ is $`-1`$. It has positive probability, because $`X_1`$ is fair and every later sign has conditional probability at least $`(1-a)/2`$. Then $`H(N)/W(N)=-1`$. By (6) and the bounds of Section 7, on $`E`$

```math
-\tfrac32W(n)\le H(n)\le-\tfrac12W(n)\qquad\text{for all }n\ge N.
```

*End of $`B_k`$.* Let $`n=e_k`$. By (9) and the rule for $`e_k`$, $`P^{(k)}\ge\frac12c_4\varepsilon T\,W(s_k)\ge2W(s_k)=2W(n)`$. The dust sum and the earlier $`P^{(i)}`$ are positive. So $`S_{e_k}\ge-\frac32W(n)+2W(n)\gt 0`$.

*End of $`C_{k-1}`$.* Let $`n=s_k`$. Then $`D(n)\le2\varepsilon Z(n)\le\frac{2\varepsilon}8W(n)\le\frac1{32}W(n)`$ and $`\sum_{i\lt k}P^{(i)}\le\sum_{i\lt k}e_i\le\frac18W(n)`$. So $`S_{s_k}\le(-\frac12+\frac1{32}+\frac18)W(n)\lt 0`$.

Hence on $`E`$ we have $`S_{s_k}\lt 0\lt S_{e_k}`$ for every $`k\ge1`$. The steps are $`\pm1`$, so $`S`$ has a zero in each interval $`(s_k,e_k)`$. Therefore

```math
\mathbb P(S_n=0\text{ for infinitely many }n)\ \ge\ \tfrac12\,\mathbb P(\text{prefix})\gt 0.
```

This proves (i).

## 9. Escape with positive probability for the same array

Take the same dust prefix and let every heavy sign up to $`N`$ be $`+1`$. Then $`H(N)/W(N)=1`$, and on $`E`$ equation (6) gives $`H(n)\ge\frac34W(n)`$ for all $`n\ge N`$. The dust sum and all finished lanes are positive. In a phase of type C this gives $`S_n\ge\frac34W(n)`$. In $`B_k`$ with $`n\ge2s_k`$ the running lane is positive too. For $`s_k\le n\le2s_k`$, (9) and (5) give $`P^{(k)}(n)\ge-C_1'\varepsilon Z(s_k)\ge-C_1'\varepsilon W(s_k)/R_k`$. With $`C_1=2C_1'`$ and $`R_k\ge C_1\varepsilon`$ this is at least $`-\frac12W(s_k)`$. So in all cases $`S_n\ge\frac14W(n)`$. Since $`W(n)\to\infty`$, $`S_n\to+\infty`$ on $`E`$. This proves (ii) and Theorem 1. $`\blacksquare`$

## 10. Remarks

1. *Consistency with the known positive results.* Zhang and Cui prove escape for all arrays when $`c\ge3/4`$ and under an inequality for smaller $`c`$. Qian (issue 10033, not yet reviewed when we read it) gives a proof under $`-\log(1-c)\gt \log(a/c)-1+2c/a`$, which covers $`c\ge0.51`$. We compare with that statement but do not use it. At the pair of Corollary 2 this inequality fails, and so it does at three other pairs of the region (certified by the checker).
2. *Size of the region.* A numerical evaluation gives $`A(c)\gt a_*(c)`$ for $`c`$ up to about $`0.50030`$. The pair $`c=0.5003`$, $`a=0.8535`$ is certified by intervals. For fixed $`c`$ the range of $`a`$ is $`(a_*(c),A(c))`$, for example up to $`a=0.875`$ at $`c=0.5001`$ (certified).
3. *What stays open.* Nothing of the question as stated. The exact set of pairs for which every array forces escape is not determined here. Pairs outside both our region and the known escape regions remain undecided.
4. *The array is computable.* The constants $`\varepsilon,T,R_k,N`$ can be computed from $`c,a,h`$ (take these rational, as in Corollary 2), in the order of choice of Section 7. Every constant $`C,c_i`$ above comes from finitely many explicit inequalities. The $`O(1)`$ terms come from integer parts and are bounded by explicit numbers, so each statement "for $`N`$ large" has an explicit threshold. The probability bounds are explicit too. If $`T`$ and all $`R_k`$ are taken rational, then $`Z,W,V`$ are rational and both phase rules are comparisons of rational numbers, so each set $`A_n`$ is found by a finite computation. We do not carry out this computation. The phases are enormous for the pair of Corollary 2, because $`g-\theta`$ is about $`4.3\cdot10^{-4}`$.
5. *A long transient.* A reader who runs the dust recursion at the pair of Corollary 2 will first see dust grow faster than $`n^g`$. This does not contradict $`\theta\lt g`$. The windows reach back to a fraction $`q'=5/1672`$ of the past, so they still touch the prefix, where the local rate is 1, until ordinal about $`L/q'\approx334L`$. In the checker, with $`N=5000`$, the local rate $`l(Z_{l+1}/Z_l-1)`$ falls below $`g`$ only at about $`213L`$. At ordinal $`10^6`$ it is about $`0.85671`$, between $`\theta\approx0.85664`$ and $`g\approx0.85708`$. Lemma 3 covers the transient with the constant $`C`$ in its upper bound.
