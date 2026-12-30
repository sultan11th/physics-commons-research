# The weak-disorder cost of the least steep Oslo ricepile is 1/18

## 0. Statement and conventions

**Theorem.** Let $`P_L(p)`$ be the probability that the pile started from slopes $`z_i=2`$ with fresh thresholds (2 with probability $`p`$, otherwise 1) relaxes to all slopes one. For every sequence with $`p\to0`$ and $`pL\to\infty`$,

```math
R_L(p)=\frac{-\log P_L(p)}{p^2L^3\log(1/p)}\longrightarrow\frac1{18}.
```

Section 1 gives the ramp criterion. Section 2 proves $`\limsup R_L\le1/18`$. Sections 3 to 9 prove $`\liminf R_L\ge1/18`$.

What is new. The criterion and the bound $`\limsup\le1/18`$ are due to X. Zhang and Z. Cui (the note that posed the question). Sections 1 and 2 are a rewritten and rechecked version of their argument. Their note also has $`\liminf R_L\gt 0`$ with a small constant, the split into disjoint height bands, of order $`\log(1/p)`$ many (their count is $`\frac{\log(1/p)}{3\log4}+O(1)`$), and the "up by at most one" property of a reachable family. The sharp bound $`\liminf R_L\ge1/18`$ is new.

Logs are natural. $`x^+=\max(x,0)`$. An *up* of an integer function $`G`$ on $`\mathbb Z`$ is a point $`q`$ with $`G(q+1)\gt G(q)`$. A *run* is a set of consecutive integers.

## 1. The criterion

Let $`n_i=i(2L+1-i)/2`$. Let $`\Delta`$ be the $`L\times L`$ matrix with $`-1`$ next to the diagonal, 2 on the diagonal, except $`\Delta_{LL}=1`$ (so $`\Delta=1`$ for $`L=1`$). Its inverse is $`\min(i,j)`$, which is nonnegative, and $`\Delta n=\mathbf 1`$. After $`u_i`$ topplings at each $`i`$ the slopes are $`2\cdot\mathbf 1-\Delta u`$. So the slopes are all one exactly when $`u=n`$.

Let $`\xi(i,r)`$, $`1\le i\le L`$, $`r\ge1`$, be independent Bernoulli($`p`$) bits, called *marks*. Put $`\xi(i,0)=0`$. When $`u_i\lt n_i`$ topplings have happened at $`i`$, use the threshold $`1+\xi(i,n_i-u_i)`$. When $`u_i\ge n_i`$, use fresh thresholds. Each bit is used for one threshold only, so this has the law of the experiment.

**Lemma 1.** The final slopes are not all one if and only if there is a nonzero $`r\in\mathbb Z_{\ge0}^L`$ with

```math
2r_i-r_{i-1}-r_{i+1}\le\xi(i,r_i)\quad(1\le i\le L),\qquad r_0=0,\ r_{L+1}=r_L.\tag{1}
```

*Proof.* Condition (1) says $`\Delta r\le\xi(\cdot,r)`$. Then $`\Delta r\le\mathbf 1`$, and $`r\le\Delta^{-1}\mathbf 1=n`$ because the inverse is nonnegative. Let $`w=n-r\ge0`$. We claim that legal topplings never give $`u_i\gt w_i`$. Suppose site $`i`$ is the first to exceed, at a moment with $`u_i=w_i`$ and $`u\le w`$ elsewhere. Its slope is at most $`(2\cdot\mathbf 1-\Delta w)_i=1+(\Delta r)_i`$. If $`r_i\ge1`$ this is at most $`1+\xi(i,r_i)`$, the current threshold. If $`r_i=0`$ it is $`1-r_{i-1}-r_{i+1}\le1`$, at most any threshold. So $`i`$ cannot topple. The choice $`r=0`$ gives $`u\le n`$ always, so the relaxation stops. At a stable end $`u\le n`$ the vector $`r=n-u`$ satisfies (1), because the slopes $`1+(\Delta r)_i`$ do not exceed the thresholds, and for $`r_i=0`$ the left side of (1) is at most 0. If a nonzero solution $`r`$ of (1) exists, then $`u\le n-r\ne n`$. If the end is not all one, $`r=n-u`$ is a nonzero solution. The claim applied to two relaxations of the same stacks gives $`u\le u'`$ and $`u'\le u`$, so the order of topplings does not matter. $`\square`$

**Paths.** For $`r`$ as in (1) put $`v_i=r_i-r_{i-1}`$ and $`v_{L+1}=0`$. Then (1) reads $`v_{i+1}\ge v_i-\xi(i,r_i)`$. The speed can rise freely. It can fall only by one, and only at a mark $`(i,r_i)`$. We call $`v_i`$ the incoming and $`v_{i+1}`$ the outgoing speed at column $`i`$.

**Lemma 2.** A nonzero solution of (1) exists if and only if there are a column $`i\le L`$ and heights $`0=r_0,r_1,\dots,r_i`$ with speeds $`v_1,\dots,v_i\ge0`$, $`v_{l+1}\ge v_l-\xi(l,r_l)`$ for $`l\lt i`$, $`v_i=1`$, and a mark at $`(i,r_i)`$. We call this a *ramp* that stops at $`i`$. One may take $`v_l=0`$ up to some column and $`v_l\ge1`$ after it, up to $`i`$.

*Proof.* Given a ramp, set $`r_l=r_i`$ for $`l\gt i`$. This satisfies (1), and $`r_i\ge v_i=1`$. Conversely let $`i_0`$ be the first column with $`r_{i_0}\gt 0`$. Then $`v_{i_0}\ge1`$. Since $`v_{L+1}=0`$ there is a first $`i\ge i_0`$ with $`v_{i+1}\le0`$. Then $`v_i\ge1`$ and $`v_i-v_{i+1}\le1`$, so $`v_i=1`$, $`v_{i+1}=0`$ and $`(i,r_i)`$ is marked. $`\square`$

So $`P_L(p)`$ is the probability that there is no ramp. All heights of a ramp satisfy $`r_l\le n_l\le L^2`$. Marks above $`n_i`$ never matter, and we may use them freely.

## 2. Upper bound: $`\limsup R_L\le1/18`$

**2.1 High speeds.** *There is an absolute $`C`$ such that, with $`V=\lceil Cp^{2/3}L\rceil`$, the probability of a ramp with a speed above $`V`$ tends to 0.*

Let $`k\ge V+1`$ be the largest speed. Look at the changes of speed from the last time at speed $`k`$ to the stop. There are drops (by one, at marks) and rises. The rises cut the drops into groups of drops that follow each other with no rise between. Inside each group pair the first drop with the second, the third with the fourth, and so on. At most one drop per group stays unpaired. Let $`m`$ be the number of pairs and $`s`$ the number of rises. There are at most $`s+1`$ groups and at least $`k+s`$ drops, so $`k+s\le2m+s+1`$ and $`2m\ge k-1\ge V`$.

A pair has columns $`i\lt j`$ and a speed $`v\ge1`$ between them. The incoming speed at $`i`$ is $`v+1`$, the outgoing speed at $`j`$ is $`v-1`$, and $`r_j=r_i+(j-i)v`$. Let $`(i',j')`$ be the next pair, with speed $`w`$. Between $`j`$ and $`i'`$ any two drops have a rise between them, so the speed falls by at most one over any part of this stretch. The incoming speed at $`i'`$ is $`w+1`$. Hence $`w+1\ge v-2`$, and every speed $`u`$ in the stretch satisfies $`v-2\le u\le w+2`$. So $`w\ge v-3`$ and

```math
(v-2)(i'-j)\le r_{i'}-r_j\le(w+2)(i'-j).
```

After the last pair the speed falls from $`v-1`$ to 0 with net fall at most one, so the last pair has $`v\in\{1,2\}`$.

Now count the possible lists of $`m`$ pairs. There are at most $`\binom L{2m}\le(eL/2m)^{2m}`$ choices of columns. Let $`v_1,\dots,v_m`$ be the speeds. The numbers $`v_{l+1}-v_l+3\ge0`$ sum to $`v_m-v_1+3(m-1)\le3m`$, so there are at most $`2\cdot2^{4m}`$ choices of speeds. The first marked height has at most $`L^2`$ values. Across the gap $`l`$ there are at most $`(v_{l+1}-v_l+4)(i'-j)+1\le(v_{l+1}-v_l+5)(i'-j)`$ values of the next height. The first factors sum to at most $`5m`$ and the gaps to at most $`L`$, so by the mean inequality the product over the $`m-1`$ gaps is at most $`(5m/(m-1))^{m-1}(L/(m-1))^{m-1}\le(C'L/m)^m`$ for $`m\ge2`$, and it is 1 for $`m=1`$ (note $`2m\le L`$). The $`2m`$ marks lie in different columns, so they are all present with probability $`p^{2m}`$. The probability in question is at most

```math
2L^2\sum_{m\ge V/2}\Big(\frac{C''L^3p^2}{m^3}\Big)^m.
```

For $`C`$ large the base is at most $`1/2`$, and the sum is at most $`4L^22^{-V/2}`$. This tends to 0 since $`p^{2/3}L=L^{1/3}(pL)^{2/3}\ge L^{1/3}`$ eventually.

**2.2 A sufficient test.** Fix $`a\gt 1`$, $`B=aL`$, $`b(x)=\frac{x(2B-x)}{2(B-x)}`$ on $`[0,L]`$ and $`b_i=b(i)`$. Since $`b=\frac{B^2}{2(B-x)}-\frac{B-x}2`$, we have $`b'(x)-1=\frac{x(2B-x)}{2(B-x)^2}\ge0`$, $`b`$ is convex, $`b(0)=0`$, and $`b_i\ge i`$. Put $`u=\lceil pL\rceil`$.

*Claim.* There is no ramp if the following three conditions hold. (i) No ramp has a speed above $`V`$. (ii) There is no mark with $`1\le r\le b_i(u+1)`$ in any column $`i`$. (iii) No two marks are at $`(j,r)`$ and $`(j+h,r+hv)`$ with $`1\le j\lt j+h\le L`$, $`u\le v\le V`$ and

```math
b_jv\lt r\le b_j(v+1),\qquad 0\lt h(b'(j)-1)v\lt r-b_jv.\tag{2}
```

*Proof.* Suppose a ramp stops at $`i_*`$. For its columns put $`I_i=v_i-r_i/b_i`$ and $`O_i=v_{i+1}-r_i/b_i`$, with $`v_{i_*+1}=0`$. First, $`I_1=v_1(1-1/b_1)\ge0`$. For $`i\ge2`$,

```math
I_i-\frac{b_{i-1}}{b_i}O_{i-1}=\frac{v_i(b_i-1-b_{i-1})}{b_i}\ge0,\tag{3}
```

because $`b'\ge1`$. At the stop $`(i_*,r_{i_*})`$ is marked, so (ii) gives $`O_{i_*}=-r_{i_*}/b_{i_*}\lt -(u+1)\lt -1`$. Let $`i`$ be the first column with $`O_i\lt -1`$. By (3), $`I_i\ge0`$ or $`I_i\ge-b_{i-1}/b_i\gt -1`$. So $`O_i\lt I_i`$, there is a drop at $`i`$, and with $`v=v_i\ge1`$ we get $`v-1-r_i/b_i\lt -1`$, that is $`r_i\gt b_iv`$ and $`I_i\lt 0`$.

Look at the last change of speed before column $`i`$. If there is none, then $`r_i=iv\le b_iv`$, a contradiction. Let it be at column $`j\lt i`$, so $`v_{j+1}=\dots=v_i=v`$. If $`O_j\ge0`$, then (3) and $`O_l=I_l`$ for $`j\lt l\lt i`$ give $`I_i\ge0`$, a contradiction. So $`O_j\lt 0`$, that is $`r_j\gt b_jv`$. If the change at $`j`$ were a rise, then $`v_j\le v-1`$. By (3) and $`O_{j-1}\ge-1`$ we have $`I_j\gt -1`$, so $`r_j/b_j\lt v_j+1\le v`$, a contradiction. So the change is a drop and $`(j,r_j)`$ is marked. Since $`O_j\ge-1`$ we have $`r_j\le b_j(v+1)`$. By (ii), $`r_j\gt b_j(u+1)`$, so $`v\gt u`$. By (i), $`v\le V`$. With $`h=i-j`$ we have $`r_i=r_j+hv\gt b_iv`$, hence $`r_j-b_jv\gt (b_i-b_j-h)v\ge h(b'(j)-1)v\gt 0`$ by convexity. So the marks at $`j`$ and $`i`$ violate (iii). $`\square`$

**2.3 The cost.** Fix $`j,v`$. The values $`r-b_jv`$ in (2) lie in $`(0,b_j]`$ with spacing one, so their sum is at most $`(b_j+1)^2/2\le b_j(b_j+3)/2`$. Since $`b_j/(b'(j)-1)=B-j`$ and $`b_j(B-j)=j(2B-j)/2`$, the number of pairs in (2) for $`j,v`$ is at most

```math
\frac1v\Big[\frac{j(2B-j)}4+\frac{3B}2\Big].
```

Summing over $`1\le j\le L`$, the number of pairs is at most

```math
\Big[\Big(\frac a4-\frac1{12}\Big)L^3+2aL^2\Big]\sum_{v=u}^V\frac1v,\qquad\sum_{v=u}^V\frac1v\le1+\log\frac Vu\le\tfrac13\log\tfrac1p+O(1).\tag{4}
```

Here $`V/u\le Cp^{-1/3}+1/(pL)`$. The number of sites in (ii) is at most $`Lb(L)(u+1)=O_a(L^2(pL+2))`$.

Condition (i), the absence of each site in (ii) and the absence of each pair in (iii) are decreasing events in independent bits. By Harris' inequality the probability that all hold is at least the product of their probabilities. Hence

```math
-\log P_L\le o(1)+O_a\big(pL^2(pL+2)\big)-\log(1-p^2)\Big[\Big(\frac a4-\frac1{12}\Big)L^3+2aL^2\Big]\Big[\tfrac13\log\tfrac1p+O(1)\Big].
```

Since $`pL\to\infty`$, the second term is $`O_a(p^2L^3)`$. Also $`p^2L^3\log(1/p)\to\infty`$. So $`\limsup R_L\le\frac13(\frac a4-\frac1{12})`$ for every $`a\gt 1`$. Let $`a\downarrow1`$. The limit is $`\frac13\cdot\frac16=\frac1{18}`$. $`\square`$

## 3. Lower bound: parameters and bands

Fix constants $`x_0\in(0,\frac1{32}]`$, $`M\ge16`$, then $`\omega\in(0,1)`$ and integers $`m\ge2`$, $`J\ge1`$. They are chosen in Section 8 and do not depend on $`p,L`$. Let $`K\gt 0`$ be real. The *band* of $`K`$ is the set of heights $`KL\le r\lt MKL`$. In Sections 3 to 8 only the marks in this band are kept. Put

```math
h=\Big\lceil\frac{\omega L}{mK}\Big\rceil,\quad W=mh,\quad j_0=\Big\lceil\frac{x_0L}{2h}\Big\rceil,\quad j_1=\lfloor L/h\rfloor .
```

All statements are for $`K\ge K_*`$ and $`L/K\ge K_*`$, where $`K_*`$ depends only on the constants. $`O(\cdot)`$ and $`o(1)`$ are uniform: $`O`$ depends on the constants only, and $`o(1)\to0`$ as $`\min(K,L/K)\to\infty`$. For $`K_*`$ large we have

```math
\omega L/K\le W\le2\omega L/K,\quad j_0\ge\max(3,m),\quad j_0h\le x_0L,\quad h\ge2.
```

Let $`E_K`$ be the event that no ramp exists when only the marks in the band are present. No ramp with all marks implies $`E_K`$.

*Row* $`a\in\mathbb Z`$ is the set of heights $`ah\le r\lt (a+1)h`$. We write $`[r]=\lfloor r/h\rfloor`$ for the row of $`r`$. Heights are taken in all of $`\mathbb Z`$ to avoid edge terms. A row is *inside* an interval if all its heights are.

## 4. The generated field

The *cap* is $`c_j(a)=\max(1,\lceil(a+1)/j\rceil)`$. We define $`\beta_j:\mathbb Z\to\{1,2,\dots\}`$ for $`j_0\le j\le j_1`$ and $`g(i,r)`$ for $`j_0h\le i\le j_1h`$. Start with $`\beta_{j_0}=c_{j_0}`$. Given $`\beta_j`$, put

```math
g(jh,r)=\beta_j([r]),\qquad g(i+1,r)=\min\{k\ge1:g(i,r-k)\le k\}\quad(jh\le i\lt (j+1)h-1).\tag{5}
```

Next, put

```math
\beta_{j+1}(a)=\min\{c_{j+1}(a),\ q_{j+1}(a),\ e_{j+1}(a)\},\qquad q_{j+1}(a)=\min\{k\ge1:\beta_j(a-k)\le k\}.\tag{6}
```

The minima exist, since all labels at negative heights are 1. The term $`e`$ comes from the *pair rule*:

**Pair rule.** Take a marked point $`X=(i_1,r_1)`$ in the band with $`j_0h\lt i_1`$, $`h\nmid i_1`$ and $`k=g(X)\ge3`$. Take an integer $`t`$ with $`W\le t\le L/K`$ such that $`Y=(i_1+t,\ r_1+(k-1)t)`$ is a marked point in the band. Put $`j'=\lceil(i_1+t+W+h)/h\rceil`$, $`T'=j'h-i_1`$ and $`\delta'=T'-t`$, so $`W+h\le\delta'\lt W+2h`$. If $`j'\le j_1`$, then the rows inside $`[r_1+(k-1)T'-\delta',\ r_1+(k-1)T']`$ get the label $`k-1`$ in $`e_{j'}`$, and the other rows inside $`[r_1+(k-1)T'-\delta',\ r_1+kT']`$ get the label $`k`$ in $`e_{j'}`$. $`e_{j'}(a)`$ is the smallest label that row $`a`$ gets, or $`\infty`$.

Since $`j'h\gt i_1`$, the field $`\beta_{j'}`$ uses only earlier strips. The fields depend only on marks in the band.

**Unwinding.** If $`i=jh+s`$ with $`0\le s\lt h`$ and $`k=g(i,r)`$, then (5) gives $`r=r_0+k_1+\dots+k_s`$ with

```math
\beta_j([r_0])\le k_1\le\dots\le k_s=k\tag{7}
```

(for $`s=0`$: $`r=r_0`$ and $`\beta_j([r_0])=k`$). Conversely (7) with $`\le k`$ at the end implies $`g(i,r)\le k`$.

**Lemma 3 (closed).** (C) If $`k\ge g(i,r)`$ and $`i\lt j_1h`$, then $`g(i+1,r+k)\le k`$. Hence, if $`g(i,r)\le k_1\le\dots\le k_s`$, then $`g(i+s,r+k_1+\dots+k_s)\le k_s`$. If the new column is $`(j+1)h`$, then even $`q_{j+1}([r+k])\le k`$.

*Proof.* Inside a strip this is (5). Let $`i+1=(j+1)h`$. Unwind $`r=r_0+k_1+\dots+k_{h-1}`$ and put $`k_h=k`$. Then $`r_0+k_1h\le r+k\le r_0+kh`$. So $`[r+k]=[r_0]+c`$ with an integer $`k_1\le c\le k`$. As $`\beta_j([r_0])\le k_1\le c`$, (6) gives $`q_{j+1}([r_0]+c)\le c\le k`$. The second statement follows by induction, since the value after a step at speed $`k_l`$ is at most $`k_l\le k_{l+1}`$. $`\square`$

**Lemma 4 (bounds).** (a) $`g(i,r)\le\max(1,\lceil(r+h)/i\rceil)`$. (b) $`g(i,r)\ge2`$ if $`r\ge i`$.

*Proof.* (a) Let $`k`$ be the right side, $`i=jh+s`$, $`r'=r-ks`$, $`a'=[r']`$. Then $`(a'+1)h\le r'+h\le ki-ks=kjh`$. So $`c_j(a')\le k`$, and (7) with all speeds $`k`$ gives $`g(i,r)\le k`$. (b) We show $`\beta_j(a)\ge2`$ for $`a\ge j`$. This holds for $`c_j`$. If it holds for $`j`$ and $`a\ge j+1`$, then $`q_{j+1}(a)=1`$ would need $`\beta_j(a-1)=1`$ with $`a-1\ge j`$, which is false. Labels of the pair rule are at least 2. Inside a strip, $`g(i,r)=1`$ needs $`\beta_j([r-s])=1`$, so $`[r-s]\lt j`$ and $`r\lt jh+s=i`$. $`\square`$

**Lemma 5 (labels are attainable).** Let $`a\ge0`$, $`r`$ in row $`a`$ and $`k\ge\beta_j(a)`$. Then there is a path $`0=r_0,\dots,r_{jh}=r`$ with speeds $`\ge0`$ such that the outgoing speed $`k`$ is allowed at its end, and whose drops are at marks of the band in columns before $`jh`$. If $`X=(i,r)`$ is a point with $`h\nmid i`$ and $`r\ge i`$, then there is such a path to $`X`$ with incoming speed exactly $`g(X)`$.

*Proof.* Induction on $`j`$. Since speeds can rise freely, $`k=\beta_j(a)`$ is enough for the first part.

*Cap.* If $`k=c_j(a)`$, then $`0\le r\lt (a+1)h\le kjh`$. So $`r`$ is the sum of $`jh`$ integers equal to $`\lfloor r/jh\rfloor`$ or $`\lceil r/jh\rceil\le k`$, in nondecreasing order.

*Transport.* If $`k=q_j(a)`$ and $`a-k\ge0`$, go to height $`r-kh`$ in row $`a-k`$ at column $`(j-1)h`$ and take $`h`$ steps of speed $`k`$. If $`a-k\lt 0`$, then $`c_j(a)\le a+1\le k`$, and the cap case applies.

*Second part for the strip after $`j`$.* Let $`k=g(X)`$, $`i=jh+s`$. By Lemma 4, $`k\ge2`$, and $`(k-1)i\lt r+h`$. Unwind as in (7). Then $`r\le r_0+k(h-1)`$, so $`r_0\gt (k-1)j_0h-h-k(h-1)\ge(2k-4)h+k\gt 0`$, because $`j_0\ge3`$. So $`[r_0]\ge0`$. Take the path to $`r_0`$ with outgoing speed $`k_1`$ and continue with $`k_1,\dots,k_s`$.

*Pair rule.* Reach $`X`$ with incoming speed $`k\ge3`$ (note $`r_1\ge KL\ge i_1`$). The mark at $`X`$ allows the outgoing speed $`k-1`$. Go to $`Y`$ with speed $`k-1`$. The mark at $`Y`$ allows the speed $`k-2\ge1`$. For $`0\le s\le\delta'`$ take $`s`$ steps of speed $`k-2`$ and $`\delta'-s`$ steps of speed $`k-1`$. This gives every height $`r_1+(k-1)T'-s`$ at column $`j'h`$, with outgoing speed $`k-1`$. Without a drop at $`Y`$, take $`s`$ steps of speed $`k-1`$ after $`X`$ and $`T'-s`$ steps of speed $`k`$, for $`0\le s\le T'`$. This gives every height $`r_1+kT'-s`$ with outgoing speed $`k`$. The two families cover the interval of the rule with outgoing speed at most $`k`$. All drops are in columns before $`j'h`$. $`\square`$

**Lemma 6 (up by at most one).** (U) $`g(i,r+\sigma)\le g(i,r)+1`$ for $`0\le\sigma\le W`$.

*Proof.* First we show $`\beta_j(a+b)\le\beta_j(a)+1`$ for $`0\le b\le m`$, by induction on $`j`$. It suffices that each of the labels in (6) has a partner. For caps: $`(a+b+1)/j\le(a+1)/j+1`$ since $`m\le j_0\le j`$, and if $`a+1\le0`$ then $`(a+b+1)/j\le1`$. For $`q_{j+1}`$: let $`k=q_{j+1}(a)`$ and $`b\ge1`$. By induction $`\beta_j(a-k+b-1)\le k+1`$, so $`q_{j+1}(a+b)\le k+1`$. So $`u_{j+1}=\min(c_{j+1},q_{j+1})`$ has the property. For a pair $`X,Y`$ let $`a^*=[r_1+kT']`$. Lemma 3 from $`X`$ with constant speed $`k`$ gives $`q_{j'}(a^*)\le k`$, hence $`u_{j'}(a^*+b)\le k+1`$ for $`0\le b\le m`$. If row $`a`$ has the label $`k`$ from the pair, then $`a\le a^*`$. For $`0\le b\le m`$ row $`a+b`$ is either inside the interval of the pair, with a label at most $`k`$, or $`a^*\le a+b\le a^*+m`$, with a label at most $`k+1`$. If row $`a`$ has the label $`k-1`$, then the heights of row $`a+b`$ are at most $`r_1+(k-1)T'+mh\le r_1+kT'`$, since $`T'\ge W`$. So row $`a+b`$ is inside the interval of the pair and has a label at most $`k`$.

Now let $`i=jh+s`$, $`0\le s\lt h`$, and unwind $`r=r_0+k_1+\dots+k_s`$. If $`\sigma\lt s`$, add one to the last $`\sigma`$ speeds. If $`\sigma\ge s`$, start from $`r_0+\sigma-s`$ and add one to all $`s`$ speeds. The rows of $`r_0+\sigma-s`$ and $`r_0`$ differ by at most $`\lceil\sigma/h\rceil\le m`$, so the start label grows by at most one. In both cases (7) gives $`g(i,r+\sigma)\le k+1`$. $`\square`$

**Lemma 7 (long runs).** (I) For all $`i,k`$, the set $`\{r:g(i,r)\le k\}`$ is a union of runs of at least $`W`$ integers (infinite runs are allowed).

*Proof.* First, $`\{a:\beta_j(a)\le k\}`$ is a union of runs of at least $`m`$ rows. For caps the set is a half-line. For transport it is $`\bigcup_{k'\le k}(\{\beta_j\le k'\}+k')`$. For the pair rule, the interval with label $`k-1`$ has $`\delta'+1\gt (m+1)h`$ heights, so it has at least $`m`$ rows inside, and these are consecutive. The larger interval also has consecutive rows inside, at least $`m`$. By (5) the points inside a strip satisfy $`\{g(i+1,\cdot)\le k\}=\bigcup_{k'\le k}(\{g(i,\cdot)\le k'\}+k')`$. $`\square`$

**Lemma 8 (variation).** Let $`G:\mathbb Z\to\{1,2,\dots\}`$ satisfy (U) and (I). Then two different ups differ by at least $`W`$. An interval $`[A,A+N]`$ contains at most $`1+N/W`$ ups $`q\lt A+N`$, each of size one, and

```math
\sum_{q=A}^{A+N-1}(G(q)-G(q+1))^+\le G(A)+1+N/W.
```

*Proof.* By (U) an up has size one. Let $`q\lt q'`$ be ups with $`q'-q\le W-1`$. By (U) from $`q`$, $`G(q')+1=G(q'+1)\le G(q)+1`$, so $`G(q')\le G(q)`$. In $`\{G\le G(q')\}`$ the maximal run that contains $`q'`$ ends at $`q'`$, and it does not contain $`q+1`$, because $`G(q+1)=G(q)+1`$. So it has at most $`W-2`$ points. This contradicts (I). The last claim holds since falls minus ups equals $`G(A)-G(A+N)\le G(A)`$. $`\square`$

## 5. Regularisation

Put $`G(i,r)=\min_{s\ge0}\{g(i,r+s)+\lceil Js/W\rceil\}`$. The minimum exists since the second term grows.

**Lemma 9.** $`G\le g`$. $`G`$ satisfies (C), (U), (I), the bounds of Lemma 4, and (D) $`G(i,r)\le G(i,r+s)+\lceil Js/W\rceil`$ for $`s\ge0`$. In any run of $`N`$ heights starting at $`A`$, the number of $`r`$ with $`G(i,r)\lt g(i,r)`$ is at most $`\frac2J(W g(i,A)+N)`$.

*Proof.* $`G\le g`$ is the choice $`s=0`$. Lemma 4 (a) follows, and (b) since $`r+s\ge i`$. (D) follows from $`\lceil x+y\rceil\le\lceil x\rceil+\lceil y\rceil`$. (U) follows by shifting the minimiser. (I) holds since $`\{G\le k\}=\bigcup_s(\{g\le k-\lceil Js/W\rceil\}-s)`$.

(C): let $`k\ge G(i,r)=k_0+\lceil Js/W\rceil`$ with $`k_0=g(i,r+s)`$. If $`k-s\ge k_0`$, then (C) for $`g`$ gives $`g(i+1,r+s+(k-s))\le k-s`$, so $`G(i+1,r+k)\le k`$. Otherwise $`s''=s+k_0-k`$ satisfies $`0\lt s''\le s`$, and $`g(i+1,r+k+s'')\le k_0`$. So $`G(i+1,r+k)\le k_0+\lceil Js''/W\rceil\le k`$.

Count: write $`g(r)`$ for $`g(i,r)`$. Let $`r_1`$ be the smallest bad point of the run, with a witness $`s_1\gt 0`$, that is $`g(r_1+s_1)+\lceil Js_1/W\rceil\lt g(r_1)`$. Put $`e_1=r_1+s_1`$. Let $`r_2`$ be the smallest bad point of the run with $`r_2\ge e_1`$, and so on, up to $`r_Q`$. The bad points are covered by the runs $`[r_l,e_l)`$. The falls $`d_l=g(r_l)-g(e_l)`$ satisfy $`d_l\ge2`$ and $`d_l\gt Js_l/W`$. By (U) used repeatedly, $`g(r_{l+1})\le g(e_l)+1+(r_{l+1}-e_l)/W`$ and $`g(r_1)\le g(A)+1+(r_1-A)/W`$. The gaps are disjoint and lie in the run, so $`\sum d_l\le g(A)+Q+N/W`$. Since $`Q\le\frac12\sum d_l`$, we get $`\sum d_l\le2g(A)+2N/W`$. The number of bad points is at most $`\sum s_l\le\frac WJ\sum d_l`$. $`\square`$

## 6. The excluded pairs

**The weight.** Let $`f(x)=2x-x^2`$ and $`\ell(x,y)=f(x)/(2y)`$. Let $`\psi:[0,\infty)\to[0,1]`$ be $`C^2`$ and nonincreasing, with $`\psi=1`$ on $`[0,1-x_0]`$ and $`\psi=0`$ on $`[1,\infty)`$. Let $`\chi_1:\mathbb R\to[0,1]`$ be $`C^2`$, zero outside $`[x_0,1-x_0]`$, one on $`[2x_0,1-2x_0]`$, nondecreasing before and nonincreasing after. Let $`\chi_2:\mathbb R\to[0,1]`$ be $`C^2`$, zero outside $`[1,M/2]`$, one on $`[2,M/4]`$, nondecreasing before and nonincreasing after. Put

```math
\Psi(x,y,\theta)=\chi_1(x)\chi_2(y)\psi(\theta/\ell(x,y)),\qquad w(X,t)=\Psi\Big(\frac iL,\frac r{KL},\frac{tK}L\Big)\ \text{ for }X=(i,r).
```

$`\Psi`$ is $`C^2`$ with bounds that depend only on $`x_0,M`$. On its support $`\ell\le1/2`$, so $`w(X,t)\gt 0`$ implies $`t\lt L/(2K)`$, $`x_0L\lt i\lt (1-x_0)L`$ and $`KL\lt r\lt MKL/2`$.

For integers $`t\ge W`$, $`k\ge2`$ put

```math
T=t+W+2h,\qquad\tau(k,t)=(T,\ (k-1)T-h).
```

Let $`N_0=\lceil MK/x_0\rceil`$. By Lemma 4 (a), for $`K_*`$ large, $`G\le g\le N_0`$ at all points $`X`$ with $`w(X,t)\gt 0`$ and at all points $`X+\tau(k,t)`$ with $`k\le N_0`$ (their height is at most $`MKL/2+N_0T=MKL/2+O(L)`$). These points have columns in $`[j_0h,j_1h]`$, and height at least column, so $`G\ge2`$ there.

**Definition.** $`\mathcal S=\mathcal S(g)`$ is the set of $`(X,t)`$ with integer $`t\ge W`$, $`w(X,t)\gt 0`$, $`h\nmid i`$, $`g(X)=G(X)=:k`$ and $`G(X+\tau(k,t))\ge k`$. To $`(X,t)`$ belong the two points $`X`$ and $`Y=X+t(1,k-1)`$.

$`Y`$ lies in the band, since its height is at most $`MKL/2+N_0L/K\lt MKL`$. The two points determine $`(X,t)`$, since $`X`$ has the smaller column.

**Lemma 10.** On $`E_K`$, for the generated field $`g`$, no $`(X,t)\in\mathcal S(g)`$ has both of its points marked.

*Proof.* Suppose both are marked. Here $`k=g(X)\ge2`$ by Lemma 4. If $`k=2`$, Lemma 5 gives a path to $`X`$ with incoming speed 2. Drop to speed 1 at $`X`$, go to $`Y`$, and stop there. This is a ramp, so $`E_K`$ fails. If $`k\ge3`$, the pair rule applies, as $`t\le L/K`$ and $`j'h\lt i+t+W+2h\le L-h\lt j_1h`$. Let $`z=r+(k-1)T'-h`$. The row of $`z`$ lies in $`[z-h+1,z+h-1]`$. This is inside the interval with label $`k-1`$, because $`\delta'\ge W+h\ge2h`$. So $`g(j'h,z)\le k-1`$. Since $`T-T'=W+2h-\delta'\gt 0`$, (C) with speed $`k-1`$ gives $`g(i+T,r+(k-1)T-h)\le k-1`$. Then $`G(X+\tau(k,t))\le k-1`$, a contradiction. $`\square`$

**Lemma 11 (few speeds at a second mark).** For a fixed point $`Z`$, the speeds $`k=G(X)`$ of the $`(X,t)\in\mathcal S`$ with second point $`Z`$ take at most $`3+J/(2\omega)`$ values. So every point belongs to at most $`D=(4+J/(2\omega))L/K`$ elements of $`\mathcal S`$.

*Proof.* Let $`k_1`$ be the smallest and $`k_2`$ the largest value, with elements $`(X_1,t_1)`$ and $`(X_2,t_2)`$. Let $`Z=(i,r)`$. From $`X_1`$ go $`t_1`$ steps with speed $`k_1`$. By (C), $`G(i,r+t_1)\le k_1`$. By (D), $`G(Z)\le k_1+\lceil Jt_1/W\rceil`$. If $`G(Z)\le k_2-2`$, then (C) with $`h`$ steps of speed $`k_2-2`$ and $`W+h`$ steps of speed $`k_2-1`$ from $`Z`$ gives $`G\le k_2-1`$ at $`Z+(W+2h,(k_2-1)(W+2h)-h)=X_2+\tau(k_2,t_2)`$. This contradicts $`(X_2,t_2)\in\mathcal S`$. So $`k_2-1\le k_1+\lceil Jt_1/W\rceil`$. Since $`t_1\le L/(2K)`$ and $`W\ge\omega L/K`$, we have $`Jt_1/W\le J/(2\omega)`$, and there are at most $`k_2-k_1+1\le2+\lceil J/(2\omega)\rceil\le3+J/(2\omega)`$ values. Given $`Z`$, the numbers $`k`$ and $`t`$ determine $`X`$, and $`t`$ has at most $`L/K`$ values. A point is the first point of at most $`L/K`$ elements. $`\square`$

## 7. Counting: every field excludes at least $`(\frac16-o(1))L^3\log M`$ pairs

**Lemma 12 (calibration identity).** Let $`\bar S=\sum w(X,t)`$ over all $`X`$ and $`t\ge W`$ with $`G(X+\tau(G(X),t))\ge G(X)`$. Then $`\bar S\ge A-E`$ with

```math
A=\sum_{t\ge W}\sum_Y\Big[w(Y-\tau(2,t),t)+\sum_{k=3}^{G(Y)}\big(w(Y-\tau(k,t),t)-w(Y,t)\big)\Big],\qquad 0\le E\le\Big(\frac Mm+o(1)\Big)L^3,
```

where the sum over $`Y`$ runs over points with $`G(Y)\le N_0`$ for which some term is not zero.

*Proof.* Fix $`X,t`$ with $`w(X,t)\gt 0`$ and let $`k_0=G(X)`$. Write $`G_k=G(X+\tau(k,t))`$. By cases,

```math
1(G_{k_0}\ge k_0)=\sum_{k=2}^{N_0}\big[1(G(X)\le k)-1(G_k\le k-1)\big]-\sum_{k_0\lt k\le N_0}1(G_k\ge k)+\sum_{2\le k\lt k_0}1(G_k\le k-1).
```

Drop the last sum. In the middle sum only $`k=k_0+1`$ can contribute. For $`k\ge k_0+2`$ take $`h`$ steps of speed $`k-2`$ and $`T-h`$ steps of speed $`k-1`$ from $`X`$. They end at $`X+\tau(k,t)`$, so $`G_k\le k-1`$ by (C).

*The sum $`A`$.* The bracket equals $`1(G_k\ge k)-1(G(X)\ge k+1)`$. Multiply by $`w(X,t)`$ and sum over $`X`$ and $`2\le k\le N_0`$. In the first part put $`Y=X+\tau(k,t)`$, in the second replace $`k+1`$ by $`k`$ and $`X`$ by $`Y`$. All relevant values of $`G`$ are between 2 and $`N_0`$. This gives $`A`$.

*The sum $`E`$.* Fix $`t`$ and the column $`i`$. We sum $`w\le1`$ over the $`r`$ with $`G(i+T,r+k_0T-h)\ge k_0+1`$. Put $`q=r+k_0T`$. By (C), $`G(i+T,q)\le k_0\lt G(i+T,q-h)`$. For given $`q`$ there are at most $`(G(i+T,q-h)-G(i+T,q))^+`$ such $`k_0`$, and $`(q,k_0)`$ determines $`r`$. The $`q`$ lie in $`[KL,MKL)`$. So the number of $`r`$ is at most

```math
\sum_q\sum_{u=q-h}^{q-1}(G(i+T,u)-G(i+T,u+1))^+\le h\big(O(K)+1+(MKL+h)/W\big)
```

by Lemma 8 for the interval that starts at $`q_0=\lceil KL\rceil-h`$, where $`G(i+T,q_0)=O(K)`$ by Lemma 4. There are at most $`L`$ columns and at most $`L/K`$ values of $`t`$. Since $`W=mh`$, we get $`E\le\frac{L^2}K\big(\frac{MKL}m+O(hK)\big)`$, and $`hL^2=o(L^3)`$. $`\square`$

**Lemma 13 (size of $`A`$).** There is $`C_1=C_1(x_0,M)`$ with

```math
A\ge L^3\Big[\Big(\frac16-\frac72x_0\Big)\log M-\frac35-C_1\omega-o(1)\Big].
```

*Proof.* Use $`x=i/L`$, $`y=r/(KL)`$, $`\theta=tK/L`$ for $`Y=(i,r)`$ and put $`b=G(Y)/K`$. By Lemma 4, $`0\le b\le y/x+O(1/K)`$ for $`x\ge x_0`$. The vector $`\tau(k,t)`$ changes $`x`$ by $`(\theta+\omega')/K`$ and $`y`$ by $`\kappa(\theta+\omega')/K-h/(KL)`$, where $`\kappa=(k-1)/K=O(1)`$ and $`\omega'=(W+2h)K/L\le4\omega`$. Here $`h/(KL)=O(K^{-2})`$. By Taylor's formula

```math
w(Y-\tau(k,t),t)-w(Y,t)=-\frac{\theta+\omega'}K(\Psi_x+\kappa\Psi_y)+O(K^{-2}).
```

Sum over $`3\le k\le G(Y)`$, which are $`O(K)`$ terms, with $`\sum1=Kb+O(1)`$ and $`\sum\kappa=Kb^2/2+O(1)`$. The bracket in $`A`$ is

```math
\Psi-\theta\Big(b\Psi_x+\frac{b^2}2\Psi_y\Big)+O(\omega)+O(1/K).\tag{8}
```

There are $`O(KL^2)`$ relevant $`Y`$ and $`O(L/K)`$ relevant $`t`$. So the errors give $`O(\omega+1/K)L^3`$ in total. Adding the terms with $`0\le t\lt W`$ changes the sum by $`O(\omega)L^3`$. The $`O(\omega)`$ constants depend only on $`x_0,M`$. For fixed $`Y`$ the function in (8) is Lipschitz in $`\theta`$ with bounded support, so the sum over $`t\ge0`$ is $`\frac LK\int_0^\infty d\theta+O(1)`$, and the $`O(1)`$ gives $`O(KL^2)=o(L^3)`$. Hence $`A\ge\frac LK\sum_YF(x,y,b)-(C_1\omega+o(1))L^3`$ with

```math
F=c_1\chi\ell-b\,\partial_x(c_2\chi\ell^2)-\frac{b^2}2\partial_y(c_2\chi\ell^2),\quad\chi=\chi_1\chi_2,\quad c_1=\int\psi\in[1-x_0,1],\quad c_2=\int\theta\psi\,d\theta\le\frac12 .
```

Since $`\partial_x\ell^2=2\ell^2f'/f`$ and $`\partial_y\ell^2=-2\ell^2/y`$,

```math
F=\chi\Big[c_1\ell+c_2\ell^2\Big(\frac{b^2}y-\frac{2bf'}f\Big)\Big]-bc_2\chi_1'\chi_2\ell^2-\frac{b^2}2c_2\chi_1\chi_2'\ell^2 .
```

The bracket is smallest at $`b=yf'/f`$, where it equals $`\frac1y(\frac{c_1f}2-\frac{c_2f'^2}4)\ge\frac1y(\frac f2-\frac{f'^2}8-\frac{x_0}2)`$, as $`f\le1`$. For the last two terms use $`\ell\le x/y`$ (from $`f\le2x`$) and $`b\le y/x+O(1/K)`$. They are at least $`-\frac x{2y}\chi_1'^+\chi_2-\frac14\chi_2'^+-O(1/K)`$. This lower bound for $`F`$ does not depend on $`b`$ and is continuous in $`(x,y)`$. The points $`Y`$ have spacing $`1/L`$ in $`x`$ and $`1/(KL)`$ in $`y`$. So the sum over $`Y`$ is $`KL^2(\int\!\!\int dx\,dy+o(1))`$.

The integrals are as follows. $`\int_0^1(\frac f2-\frac{f'^2}8)dx=\frac13-\frac16=\frac16`$. The integrand is at most $`\frac12`$ in absolute value, and $`1-\chi_1`$ is supported on a set of measure $`4x_0`$ in $`[0,1]`$. So $`\int\chi_1(\frac f2-\frac{f'^2}8-\frac{x_0}2)dx\ge\frac16-\frac52x_0\gt 0`$. Further $`\log(M/8)\le\int\chi_2\frac{dy}y\le\log M`$, $`\int\frac x2\chi_1'^+dx\le x_0`$ and $`\int\frac14\chi_2'^+dy=\frac14`$. The total is at least $`(\frac16-\frac52x_0)(\log M-\log8)-x_0\log M-\frac14`$, and $`\frac16\log8+\frac14\lt \frac35`$. $`\square`$

**Proposition 14.** For every $`x_0\in(0,\frac1{32}]`$ and $`M\ge16`$ one can choose $`\omega,m,J`$ (depending on $`x_0,M`$ only) so that for $`K\ge K_*`$ and $`L/K\ge K_*`$ every generated field satisfies

```math
|\mathcal S(g)|\ge L^3\Big[\Big(\frac16-4x_0\Big)\log M-4\Big].
```

*Proof.* Since $`w\le1`$, $`|\mathcal S|`$ is at least $`\bar S`$ minus the number of $`(X,t)`$ with $`w\gt 0`$ and $`h\mid i`$ or $`G(X)\lt g(X)`$. The columns with $`h\mid i`$ give at most $`(L/h+1)\cdot MKL\cdot L/K=o(L^3)`$, since $`h\to\infty`$ as $`L/K\to\infty`$. By Lemma 9 the points with $`G\lt g`$ give at most $`L\cdot\frac LK\cdot\frac2J(W\cdot O(K)+MKL)\le(\frac{2M}J+o(1))L^3`$. Take $`\omega\le1/C_1`$, then $`m\ge M`$ and $`J\ge2M`$. The total loss is at most $`\frac35+1+1+1+o(1)\le4`$. $`\square`$

## 8. Probability for one band

**Lemma 15 (decoupling).** Let $`\mathcal P`$ be a finite set of different two-point sets of sites with independent Bernoulli($`p`$) marks, $`0\lt p\lt 1`$. Let $`\mu=p^2|\mathcal P|`$ and let $`\Delta`$ be the sum of $`P(\text{all points of }A\cup B\text{ are marked})`$ over ordered pairs $`A\ne B`$ in $`\mathcal P`$ with $`A\cap B\neq\emptyset`$. The probability that no element of $`\mathcal P`$ is fully marked is at most $`e^{-\mu+\Delta/2}`$.

*Proof.* (Argument of Boppana and Spencer for Janson's inequality.) Number the elements and let $`B_l`$ be the event that element $`l`$ is fully marked. Fix $`l`$. Let $`F`$ be the event that no $`B_j`$ with $`j\lt l`$ happens for the elements $`j`$ that meet $`l`$. Let $`I`$ be the same for the $`j\lt l`$ that do not meet $`l`$. Then $`P(B_l|F\cap I)\ge P(B_l\cap F|I)\ge P(B_l|I)-\sum_jP(B_l\cap B_j|I)`$ over $`j\lt l`$ that meet $`l`$. Here $`P(B_l|I)=P(B_l)`$ by independence. By Harris' inequality $`P(B_l\cap B_j|I)\le P(B_l\cap B_j)`$, since $`I`$ is decreasing. So the conditional probability of "not $`B_l`$" given that no earlier event happens is at most $`1-P(B_l)+\sum_jP(B_l\cap B_j)`$. Multiply over $`l`$ and use $`1+x\le e^x`$. $`\square`$

**Lemma 16 (number of fields).** There is $`C_2`$, depending on the constants only, such that the generated field takes at most $`e^{C_2K^3}`$ values.

*Proof.* Put $`\rho^*=4MK/x_0`$. We claim that $`\beta_j(a)\lt c_j(a)`$ implies $`a\ge0`$ and $`(a+1)/j\le\rho^*`$. If the value comes from the pair rule, the heights of the row are at least $`r_1+(k-1)T'-\delta'\ge r_1\gt 0`$ and at most $`r_1+kT'\le MKL+O(L)`$ (as $`k=O(K)`$ by Lemma 4 and $`T'=O(L/K)`$). Since $`jh\ge x_0L/2`$, the claim holds for $`K_*`$ large. If it comes from transport, $`\beta_{j+1}(a')=k`$ with $`a'=a+k`$ and $`\beta_j(a)\le k\lt c_{j+1}(a')`$. If $`a+1\le kj`$, then $`a'+1\le k(j+1)`$ and $`c_{j+1}(a')\le k`$, which is false. So $`k\lt (a+1)/j`$. Then $`a\ge0`$, $`\beta_j(a)\lt c_j(a)`$, and $`(a'+1)/(j+1)\lt (a+1)/j\le\rho^*`$.

So $`\beta_j`$ is determined by its values on $`0\le a\lt n`$ with $`n=\lceil\rho^*L/h\rceil=O(K^2)`$. Here $`\beta_j(0)=1`$, since $`c_j(0)=1`$. By Lemma 6 the numbers $`1-(\beta_j(a+1)-\beta_j(a))`$, $`0\le a\le n-2`$, are nonnegative integers. Their sum is $`n-1-\beta_j(n-1)+1\lt n`$. So there are at most $`\binom{2n}n\le4^n`$ such sequences. There are at most $`L/h+1=O(K)`$ values of $`j`$, and $`g`$ is determined by the $`\beta_j`$. $`\square`$

**Proposition 17.** With the constants of Proposition 14 and $`D=(4+J/(2\omega))L/K`$, for $`K\ge K_*`$ and $`L/K\ge K_*`$ with $`pD\le1`$,

```math
P(E_K)\le\exp\Big(C_2K^3-(1-pD)\,p^2L^3\Big[\Big(\frac16-4x_0\Big)\log M-4\Big]^+\Big).
```

*Proof.* By Lemma 10, $`E_K`$ is contained in the union, over the possible values $`g`$ of the generated field, of the events that no element of the fixed set $`\mathcal S(g)`$ is fully marked. By Lemma 11 each element of $`\mathcal S(g)`$ meets at most $`2D`$ others. Each union of two different meeting elements has three points, so $`\Delta\le2D|\mathcal S|p^3`$. Lemma 15 bounds each event by $`\exp(-(1-pD)p^2|\mathcal S(g)|)`$. Use Proposition 14 and Lemma 16. $`\square`$

## 9. Product over the bands

Let $`p\to0`$, $`pL\to\infty`$. Fix $`x_0\in(0,\frac1{32}]`$, $`M\ge16`$ and $`d\in(0,\frac16)`$. Put

```math
K_b=p^{1-d}LM^b,\quad0\le b\lt n_b,\qquad n_b=\Big\lfloor\frac{(\frac13-2d)\log(1/p)}{\log M}\Big\rfloor .
```

Then $`K_b\ge p^{-d}(pL)\to\infty`$. Also $`MK_b\le p^{2/3+d}L`$, so $`L/K_b\ge p^{-2/3-d}\to\infty`$ and $`K_b^3\le p^{3d}p^2L^3`$. Finally $`pD=O(pL/K_b)=O(p^d)`$. All these bounds are uniform in $`b`$. So Proposition 17 applies to all bands once $`p`$ is small and $`pL`$ is large, and

```math
-\log P(E_{K_b})\ge p^2L^3\Big[\Big(\frac16-4x_0\Big)\log M-4-o(1)\Big]\quad\text{if }\Big(\frac16-4x_0\Big)\log M\gt 4.
```

The bands $`K_bL\le r\lt K_{b+1}L`$ are disjoint, so the events $`E_{K_b}`$ are independent. By Section 3, $`P_L(p)\le\prod_bP(E_{K_b})`$. Therefore

```math
\liminf R_L(p)\ge\Big(\frac13-2d\Big)\Big(\frac16-4x_0-\frac4{\log M}\Big).
```

The left side does not depend on $`d,x_0,M`$. Let $`M\to\infty`$, $`x_0\to0`$ and $`d\to0`$. This gives $`\liminf R_L\ge\frac1{18}`$. With Section 2, $`R_L(p)\to\frac1{18}`$. $`\blacksquare`$

## 10. Remarks

- *Boundary at the last site.* The rule $`r_{L+1}=r_L`$ enters only in Lemmas 1 and 2. A stop at column $`L`$ is allowed. The lower half uses columns up to $`(1-x_0)L+O(L/K)`$ only.
- *Dependent tests.* Pairs that share a point are handled by Harris' inequality in Section 2 and by Lemmas 11 and 15 in Section 8. Different bands use different marks.
- *Joint limit.* All errors depend on $`K`$, $`L/K`$ and $`p^d`$ only. No bound on $`\log L/\log(1/p)`$ is needed, because Lemma 16 has no factor $`\log K`$.
- *Why both halves meet.* The minimiser in Lemma 13 is $`b/y=f'/f=\frac{2(1-x)}{x(2-x)}`$. This is the curve $`1/b(x)`$ of Section 2 at $`a=1`$, scaled by $`L`$.
- *Slow convergence.* The errors include terms of relative order $`1/K`$, $`K/L`$ and $`1/\log M`$. So sizes that can be reached on a computer are far from the limit.
- *What is not covered.* Nothing is claimed for fixed $`p`$, for bounded $`pL`$, or for a rate of convergence.
