# A vacuum spacetime with a spike that makes infinitely many transitions

## 0. Statement

**BKL map.** For irrational $`u\gt 1`$ put $`\mathcal K(u)=u-1`$ if $`u\gt 2`$ and $`\mathcal K(u)=1/(u-1)`$ if $`1\lt u\lt 2`$. The Kasner exponents of $`u`$ are
$`-u/d,\ (1+u)/d,\ u(1+u)/d`$ with $`d=1+u+u^2`$.

**Main theorem.** Let $`(u_n)`$ be any periodic orbit of $`\mathcal K`$. There are a smooth vacuum metric $`g'`$ on $`(\tau_0,\infty)\times\mathbb R^3`$ with
at least one Killing field, the spacelike field $`\partial_\psi`$, a smooth embedded surface $`S\subset\mathbb R^3`$, a nonempty relatively open part $`S^\circ\subset S`$,
an infinite arithmetic progression $`J`$ of integers and times $`T_1\lt T_2\lt \dots\to\infty`$ such that the following holds. The slices are
$`\tau=`$ const, a timeline is a curve of constant spatial position (it is orthogonal to the slices), and "exponents" are the eigenvalues of
$`K'/\mathrm{tr}K'`$, where $`K'`$ is the second fundamental form of the slices.

1. (Neighbours.) On every timeline near a point of $`S^\circ`$ but not on $`S`$ the exponents follow the BKL sequence $`p^{(1)},p^{(2)},p^{(3)},\dots`$ with one
   Kasner epoch between $`T_n`$ and $`T_{n+1}`$ for all large $`n`$.
2. (Centre.) On every timeline in $`S^\circ`$ and for every large $`n\in J`$ the exponents stay at $`p^{(n-1)}`$ through the time $`T_n`$ of the $`n`$-th
   bounce. Later, inside $`(T_n,T_{n+1})`$, they pass directly from $`p^{(n-1)}`$ to $`p^{(n+1)}`$, and they stay there through $`T_{n+1}`$. During this passage the neighbours
   sit in the quiet Kasner epoch $`p^{(n)}`$. So the centre makes infinitely many spike transitions.
3. (Gradients.) A scale-free slice gradient $`\mathcal G`$ of a curvature invariant tends to $`0`$ on the neighbouring timelines. On the timelines in $`S^\circ`$ it comes back to a
   fixed positive value in every transition $`n\in J`$, $`n`$ large. The width of the region that takes part in transition $`n`$ tends to $`0`$. The spacetime
   is not locally spatially homogeneous on any set $`\{\tau\gt \tau_1\}`$.
4. (Singularity.) $`\tau\to\infty`$ is reached in finite proper time, the Kretschmann scalar is unbounded on every timeline, and the light
   cones shrink to points there. The singular boundary is spacelike.

The precise versions are Theorem 1 (Section 3), Proposition 2 (Section 4), and Theorems 3, 4, 5 (Sections 5 to 7).

**What is known and what is new.** The metric $`g'`$ is the image of a Bianchi VIII vacuum metric under the inversion of the Ernst potential (Ehlers, Geroch).
Berger and Moncrief (gr-qc/0001083) applied this transformation to Bianchi IX and obtained inhomogeneous vacuum metrics with endless
oscillations. They studied typical points and did not discuss spikes. Seeds that follow a periodic Kasner cycle were constructed by Liebscher, Haerterich,
Webster and Georgi (arXiv:1004.1989). Section 3 gives a short independent proof with the error bound (3.1), which is what the spike needs. New here are the
zero surface of the twist potential in type VIII, the proof that the potential stays far below the Killing norm there in every returning epoch,
and so, to our knowledge, the first proved spike with infinitely many transitions.

**Conventions.** $`(i,j,k)`$ is always a cyclic permutation of $`(1,2,3)`$ when all three letters occur in one formula with a cyclic structure. $`C,c\gt 0`$ are constants that depend only on
the orbit $`(u_n)`$ and, where a point $`x`$ or a compact set is fixed, on it. They may change from line to line.

## 1. The seed equations in good variables

Let $`G`$ be the universal cover of $`SL(2,\mathbb R)`$. It is diffeomorphic to $`\mathbb R^3`$. Let $`E_1,E_2,E_3`$ be left-invariant fields with $`[E_i,E_j]=e_kE_k`$, where $`e=(1,1,-1)`$,
and let $`\sigma_i`$ be the dual forms, so $`d\sigma_i=-e_i\sigma_j\wedge\sigma_k`$. The seed is

```math
g=-(a_1a_2a_3)^2d\tau^2+\sum_i a_i(\tau)^2\sigma_i^2 .
```

Put $`y_i=a_i^2`$, $`z_i=e_iy_i`$, $`B_i=(\log a_i)'`$. The vacuum equations are (Belinskii, Khalatnikov, Lifshitz)

```math
2B_i'=(z_j-z_k)^2-z_i^2,\qquad B_1B_2+B_2B_3+B_3B_1=\tfrac14F(z),\qquad F(z)=\sum z_i^2-2\sum_{i\lt j}z_iz_j .
```

Define $`V_i=-(B_j+B_k)`$ and $`\Lambda=\frac12(V_1+V_2+V_3)=-\sum B_i`$. Then $`2B_i=V_i-V_j-V_k`$, and substitution gives

```math
V_i'=z_i(z_j+z_k-z_i),\qquad y_i'=(V_i-V_j-V_k)\,y_i,\qquad (y_iy_j)'=-2V_k\,y_iy_j, \tag{1.1}
```

```math
G(V):=2\sum_{i\lt j}V_iV_j-\sum V_i^2=F(z),\qquad \Lambda'=-\tfrac12F(z). \tag{1.2}
```

**Lemma 1.1.** In type VIII all $`V_i`$ have one common strict sign, for all time. We take them positive. Then $`\Lambda`$ decreases, the solution exists for all $`\tau\ge\tau_0`$, and all products
$`y_iy_j`$ ($`i\ne j`$) decrease.

*Proof.* $`F(z)=(y_1-y_2)^2+y_3^2+2y_3(y_1+y_2)\gt 0`$. The identity $`4V_iV_j=G(V)+(V_k-V_i-V_j)^2`$ and $`G=F\gt 0`$ give $`V_iV_j\gt 0`$ for all pairs. By continuity the sign is constant in time.
With the positive sign $`\Lambda'\lt 0`$ by (1.2), so $`0\lt V_i\le2\Lambda\le2\Lambda(\tau_0)`$. Hence $`\log y_i`$ has bounded derivative and the solution cannot end at a finite $`\tau\gt \tau_0`$. The last claim is (1.1). $`\square`$

For an index $`m`$ and the other two indices $`a,b`$ put $`Y=V_m-V_a-V_b`$. From (1.1) and (1.2)

```math
y_m'=Yy_m,\quad y_a'=-(2V_b+Y)y_a,\quad y_b'=-(2V_a+Y)y_b,\quad Y^2=4V_aV_b-F(z),\quad Y'=-y_m^2+(z_a-z_b)^2, \tag{1.3}
```

```math
|V_a'|\le y_a^2+y_ay_b+y_ay_m,\qquad |F(z)-y_m^2|\le 2y_m(y_a+y_b)+(y_a+y_b)^2 . \tag{1.4}
```

**Kasner states.** If $`z=0`$, then $`V_i=\Lambda(1-p_i)`$ with $`\sum p_i=\sum p_i^2=1`$ and $`B_i=-\Lambda p_i`$. With $`w_i=\sqrt{1-p_i}`$ the constraint $`G(V)=0`$ says that the largest $`w_i`$ is the sum of the
other two. In terms of $`u`$ the three values are $`(1+u,\,u,\,1)/\sqrt d`$ in the order of increasing $`p_i`$. The index $`m`$ of the largest $`w`$ is the axis with negative exponent.

**Ideal bounce.** If $`y_a=y_b=0`$, then $`V_a,V_b`$ are constant, and

```math
y_m^2=(V^--V_m)(V_m-V^+),\qquad V^\mp=(\sqrt{V_a}\pm\sqrt{V_b})^2,\qquad V_m'=-y_m^2, \tag{1.5}
```

so $`V_m`$ falls from $`V^-`$ to $`V^+`$. A bounce keeps $`\sqrt{V_a},\sqrt{V_b}`$ and replaces $`\sqrt{V_m}=\sqrt{V_a}+\sqrt{V_b}`$ by $`|\sqrt{V_a}-\sqrt{V_b}|`$.

## 2. The labelled cycle

Fix a periodic orbit $`(u_n)_{n\ge0}`$ of $`\mathcal K`$. Each $`u_n`$ is irrational, because on rational numbers the iteration reaches $`1`$. Choose $`W^{(0)}\in(0,\infty)^3`$ whose
entries are $`1+u_0,u_0,1`$ in some order. Let $`m_n`$ be the index of the largest entry of $`W^{(n)}`$. Obtain $`W^{(n+1)}`$ from $`W^{(n)}`$ by replacing the entry $`m_n`$ by the absolute difference of
the other two. If the other two are $`(u_n,1)`$ up to a factor, the new pair of smaller entries is $`(1,u_n-1)`$ up to order, with ratio $`\mathcal K(u_n)=u_{n+1}`$. So the largest entry is always the sum of the
other two, whose ratio is $`u_n`$. Put

```math
v^{(n)}_i=2(W^{(n)}_i)^2/\textstyle\sum_l(W^{(n)}_l)^2,\qquad p^{(n)}_i=1-v^{(n)}_i .
```

These are labelled Kasner exponents, and $`p^{(n+1)}`$ is the BKL image of $`p^{(n)}`$:

```math
p^{(n+1)}_m=\frac{-p_m}{1+2p_m},\qquad p^{(n+1)}_i=\frac{p_i+2p_m}{1+2p_m}\ (i\ne m),\qquad p=p^{(n)},\ m=m_n. \tag{2.1}
```

The map (2.1) on the axis $`m_n`$ is an involution on states, so $`p^{(n-1)}`$ is obtained from $`p^{(n)}`$ by the same formula with the axis $`\beta_n:=m_{n-1}`$ in place of $`m_n`$.
Let $`k_n`$ be the third index, different from $`m_n`$ and $`\beta_n`$. The step commutes with permutations of the labels, and the permutation group is finite. So the sequence $`p^{(n)}`$ is periodic. Let $`P`$ be its least period (a multiple of the period of $`u_n`$).
In particular all $`v^{(n)}_i`$ and $`|p^{(n)}_i|`$ and all differences of two entries of $`v^{(n)}`$ are bounded below by a positive constant. Each index occurs infinitely often in
$`(m_n)`$: the numbers $`\sum_iW^{(n)}_i`$ tend to zero (over one period of $`u`$ the entries are multiplied, up to a permutation, by a factor below $`1`$, because the sum of the entries decreases in every step), while an entry that is never replaced stays constant.

**The class $`J`$.** If $`u_n`$ is not the constant golden orbit, some $`u_i\gt 2`$. Going on until the value first drops below $`2`$ we find $`j`$ with $`u_{j-1}\in(2,3)`$, $`u_j=u_{j-1}-1\in(1,2)`$. Then
$`W^{(j-1)}\propto(1+u_{j-1},u_{j-1},1)`$, and the replaced entry is $`u_{j-1}-1=u_j`$. So with $`r:=p_{\beta_j}`$, $`p_m:=p_{m_j}`$, $`p_k:=p_{k_j}`$ (exponents of $`p^{(j)}`$)

```math
p_m\lt 0\lt r\lt p_k ,\qquad u_j\in(1,2). \tag{2.2}
```

If $`u_n=\varphi=(1+\sqrt5)/2`$ for all $`n`$, take any $`j\ge1`$. Here $`W^{(j-1)}\propto(\varphi^2,\varphi,1)`$ and the replaced entry is $`\varphi-1`$, the smallest one, so $`r=\varphi/2`$, $`p_k=1/2`$, $`p_m=-1/(2\varphi)`$.
Replacing $`j`$ by $`j+P`$ we take $`j\ge2`$. Put $`J=\{n\ge j: n\equiv j \bmod P\}`$. For $`n\in J`$ we have $`p^{(n)}=p^{(j)}`$ with the same labels.

## 3. The seed

**Theorem 1.** There are a Bianchi VIII vacuum solution on $`[\tau_0,\infty)`$ and times $`t_0\lt T_1\lt t_1\lt T_2\lt t_2\lt \dots\to\infty`$ with the following properties. Write $`y_{\max}=\max_iy_i`$.

(a) For all $`n\ge1`$ and all $`t\in[T_n,T_{n+1}]`$

```math
\Big|\frac{V(t)}{\Lambda(t)}-v^{(n)}\Big|\le C\Big(\frac{y_{\max}(t)}{\Lambda(t)}\Big)^2 . \tag{3.1}
```

(b) $`y_{\beta_n}=y_{m_n}`$ at $`t_n`$, and $`y_{\max}(t_n)/\Lambda(t_n)\to0`$. At $`T_n`$ we have $`y_{\beta_n}\ge c\Lambda`$, and the other two $`y_i/\Lambda`$ tend to $`0`$.
On $`[t_{n-1},t_n]`$ the two ratios $`y_i/\Lambda`$ with $`i\neq\beta_n`$ tend to $`0`$ uniformly, and the ratio $`V_a/V_b`$ of the two components other than $`V_{\beta_n}`$ tends
uniformly to $`v^{(n)}_a/v^{(n)}_b`$.
(c) $`V_i\ge c\Lambda`$ for all $`i`$ and all $`t\ge t_0`$. $`\Lambda(t)/\Lambda(s)\ge c`$ for $`s\le t`$ in one interval $`[t_{n-1},t_{n+1}]`$. $`\int_{T_n}^{T_{n+1}}y_{\max}^2\Lambda^{-1}dt\le C`$ and $`\int_{T_n}^{T_{n+1}}\Lambda\,dt\to\infty`$.
(d) For $`n\in J`$ the third axis is negligible: $`\sup_{[T_n,T_{n+1}]}y_{k_n}/\max(y_{\beta_n},y_{m_n})\to0`$ as $`n\to\infty`$.

### 3.1 One transition

Call a state *of type $`n`$* (with parameters $`\varepsilon_1,\eta_0`$) if $`|V/\Lambda-v^{(n)}|\le\varepsilon_1`$, all $`x_i:=y_i/\Lambda\le\eta_0`$, and $`y_{m_n}`$ equals one of the other two $`y_i`$. Put $`m=m_n`$, $`a=m_{n+1}`$, and let $`b`$ be the third index. So
$`v^{(n)}_a\gt v^{(n)}_b`$. For a state of type $`n`$ put

```math
\theta=\sqrt{V_a/V_b},\qquad \bar x=\max x_i,\qquad D=-\log\max_{i\lt l}x_ix_l .
```

**Lemma 3.1.** There are $`\varepsilon_1,\eta_0,c\gt 0`$ and $`C`$ such that every solution with a state of type $`n`$ at time $`t_*`$ has times $`t_*\lt T\lt t_{**}`$ with these properties. At $`t_{**}`$ we have $`y_m=y_a`$ for the first time after $`T`$.
1. $`|\theta(t_{**})-\mathcal K(\theta(t_*))|\le C\bar x(t_*)^2`$, where $`\theta(t_{**})`$ is the ratio of the larger to the smaller of the two components other than $`a`$, each under the root, in the labelling of $`v^{(n+1)}`$.
2. $`D(t_{**})\ge(1+c)D(t_*)-C`$ and $`\bar x(t_{**})\le Ce^{-D(t_*)/2}`$.
3. For $`i\in\{a,b\}`$ and $`t\in[t_*,t_{**}]`$: $`\int_t^{t_{**}}|V_i'|\,ds\le C\,y_{\max}(t)^2/\Lambda(t_*)`$, and $`\int_{t_*}^{t_{**}}|V_i'|\,ds\le C\bar x(t_*)^2\Lambda(t_*)`$.
4. $`y_m\ge c\Lambda`$ at $`T`$, $`y_a,y_b\le\bar x(t_*)\Lambda(t_*)`$ on $`[t_*,t_{**}]`$, $`\Lambda(t_{**})\ge c\Lambda(t_*)`$, $`V_i\ge c\Lambda`$ on $`[t_*,t_{**}]`$.
5. $`t_{**}`$ and the state at $`t_{**}`$ depend continuously on the state at $`t_*`$.

*Proof.* The equations are invariant under $`\tau\to\tau/\mu`$, $`(V,y)\to\mu(V,y)`$. So let $`\Lambda(t_*)=1`$ and write $`\bar x=\bar x(t_*)`$, $`D=D(t_*)`$. Let $`\kappa=2\sqrt{V_aV_b}`$ and $`\kappa_0=\kappa(t_*)`$. We first assume on an interval $`[t_*,t]`$ that

```math
y_a,y_b\le2\bar x,\qquad |V_a-V_a(t_*)|+|V_b-V_b(t_*)|\le\varepsilon_1 , \tag{3.2}
```

and show that both hold with better constants. Under (3.2), with $`\varepsilon_1,\eta_0`$ small, $`V_a,V_b,\sqrt{V_a}-\sqrt{V_b}`$ and $`\kappa`$ are bounded below. By (1.3) and (1.4)
$`Y^2+y_m^2=\kappa^2+O(\bar x)`$, so $`|Y|\le\kappa+O(\bar x)`$, $`y_m\le C`$ and $`V_m=Y+V_a+V_b\ge(\sqrt{V_a}-\sqrt{V_b})^2-O(\bar x)\ge c`$. So (1.1) gives for each pair

```math
(y_iy_l)(t)\le e^{-2c(t-s)}(y_iy_l)(s)\qquad(s\le t). \tag{3.3}
```

*Stage I.* At $`t_*`$ the state is near $`v^{(n)}`$, where $`\sqrt{V_m}=\sqrt{V_a}+\sqrt{V_b}`$, so $`Y=\kappa+O(\bar x)\gt \kappa_0/2`$. As long as $`Y\ge\kappa_0/2`$, $`y_m`$ grows at a rate in $`[\kappa_0/2,C]`$. As $`y_m\le C`$,
this stage ends, at a time $`s_1`$ with $`s_1-t_*\le C(1+\log(1/x_m))`$.

*Stage II.* When $`|Y|\le\kappa_0/2`$, $`y_m^2\ge\kappa^2-\kappa_0^2/4-O(\bar x)\ge\kappa_0^2/2`$, and (1.3) gives $`Y'\le-\kappa_0^2/4`$. So $`Y`$ passes from $`\kappa_0/2`$ to $`-\kappa_0/2`$ within a time at most $`4/\kappa_0`$ and never returns.
Let $`T`$ be the unique zero of $`Y`$. Then $`y_m(T)\ge\kappa_0/\sqrt2`$.

*Stage III.* Now $`Y\le-\kappa_0/2`$, so $`y_m`$ decays at least like $`e^{-\kappa_0t/2}`$. Then $`Y^2=\kappa^2-y_m^2+O(\bar x)`$ shows that after a bounded time $`Y\le-\kappa+\delta`$ with $`\delta`$ as small as we like (for $`\eta_0`$ small). From then on
$`(\log(y_m/y_a))'=2Y+2V_b\le-4\sqrt{V_aV_b}+2V_b+2\delta\le-c`$, because $`V_a\gt V_b`$. So $`y_m=y_a`$ is reached. At $`T`$ we have $`y_m\gt y_a`$. Let $`t_{**}`$ be the first such time after $`T`$.

*Closing (3.2).* Up to $`T`$ we have $`Y\ge0`$, so (1.3) shows that $`y_a,y_b`$ decrease, with rates at least $`2V_b`$ and $`2V_a`$. After $`T`$ the rate of $`y_b`$ is $`-(2V_a+Y)\le-(2V_a-2\sqrt{V_aV_b})+O(\bar x)\le-c`$, so $`y_b`$ decreases all the time. For $`t\in[T,t_{**}]`$ we have $`y_a\le y_m`$, so

```math
y_a^2\le y_ay_m\le (y_ay_m)(t_*)\le\bar x^2 . \tag{3.4}
```

So $`y_a,y_b\le\bar x`$ on $`[t_*,t_{**}]`$. For item 3 use (1.4). The products have integral at most $`Cy_iy_l(t)`$ from $`t`$ on, by (3.3). The square $`y_b^2`$ decays exponentially. The square $`y_a^2`$ decays exponentially up to $`T`$ and is
bounded by $`y_ay_m`$ after $`T`$. So $`\int_t^{t_{**}}|V_i'|\le C(y_ay_m+y_by_m+y_ay_b+y_a^2+y_b^2)(t)\le Cy_{\max}(t)^2`$. For $`t=t_*`$ this is $`C\bar x^2`$, which is less than $`\varepsilon_1`$ if $`\eta_0`$ is small. This closes (3.2) by continuity
and proves items 3 and 4. For $`\Lambda`$ note that $`\Lambda\ge V_a/2\ge c`$.

*Item 2.* As $`y_m`$ equals another $`y_i`$ at $`t_*`$, $`D\le2\log(1/x_m)`$. The growth rate of $`y_m`$ is at most $`C`$ and $`y_m(T)\ge c`$, so $`T-t_*\ge cD-C`$. By (3.3) all products at times $`t\ge T`$ are at most $`Ce^{-(1+c)D}`$. At $`t_{**}`$ we have
$`y_a=y_m=(y_ay_m)^{1/2}\le Ce^{-(1+c)D/2}`$. Moreover $`y_b(t_{**})\le y_b(T)\le (y_by_m)(T)/y_m(T)\le Ce^{-(1+c)D}`$. Division by powers of $`\Lambda(t_{**})\ge c`$ changes only the constants.

*Item 1.* At $`t_{**}`$, $`Y=-\sqrt{\kappa^2-F}`$ with $`0\le F\le C\bar x(t_{**})^2\le Ce^{-D}\le C\bar x^2`$ (note $`e^{-D}\le\bar x^2`$). So $`V_m=(\sqrt{V_a}-\sqrt{V_b})^2+O(\bar x^2)`$ and $`\sqrt{V_m}=\sqrt{V_a}-\sqrt{V_b}+O(\bar x^2)`$. By item 3 the ratio $`\sqrt{V_a/V_b}`$ at $`t_{**}`$ is $`\theta(t_*)+O(\bar x^2)`$.
So the ratio of the components $`\{m,b\}`$ is $`\theta-1`$ or $`1/(\theta-1)`$ up to $`O(\bar x^2)`$, where the choice is that of $`u_n`$. This is $`\mathcal K(\theta)`$, as $`\theta`$ is close to $`u_n`$ and $`u_n\neq2`$.

*Item 5.* $`Y'\lt 0`$ at $`T`$, and $`\log(y_m/y_a)`$ has the strictly negative derivative $`2(V_m-V_a)`$ at $`t_{**}`$, because there $`V_m=(\sqrt{V_a}-\sqrt{V_b})^2+O(\bar x^2)\lt V_a`$. The function $`\log(y_m/y_a)`$ is positive on $`[T,t_{**})`$. So both times are
continuous by the implicit function theorem. $`\square`$

### 3.2 Shooting

Over one period the derivative $`\prod|\mathcal K'(u_i)|`$ is larger than $`1`$, because $`|\mathcal K'|=1`$ on $`(2,\infty)`$, $`|\mathcal K'(u)|=(u-1)^{-2}\gt 1`$ on $`(1,2)`$, and every orbit enters $`(1,2)`$. Let $`q`$ be the period of $`(u_n)`$, let $`\mu\gt 1`$ be the $`q`$-th root of the product, and put $`\gamma_n=\mu^{-n}\prod_{i\lt n}|\mathcal K'(u_i)|`$.
This is a periodic positive sequence with $`|\mathcal K'(u_n)|\gamma_n=\mu\gamma_{n+1}`$.

*Initial data.* For small $`\eta\gt 0`$ and $`\theta`$ near $`u_0`$ take at $`t_0`$: $`y_1=y_2=y_3=\eta`$, $`V_b=v^{(0)}_b`$, $`V_a=\theta^2V_b`$, $`V_m=V_a+V_b+\sqrt{4V_aV_b-F(z)}`$. This satisfies the constraint, is continuous in $`\theta`$, and has type $`0`$ if $`\eta`$ and $`|\theta-u_0|`$ are small. Here $`D_0=2\log(1/\eta)+O(1)`$ is as large as we like.
Let $`D_n,\bar x_n,\theta_n`$ be the values at the $`n`$-th crossing $`t_n`$, as long as the types continue. If $`D_0`$ is large, item 2 gives by induction

```math
D_n\ge(1+c/2)^nD_0,\qquad \bar x_{n+1}\le Ce^{-D_n/2}, \tag{3.5}
```

with constants that do not depend on $`n`$. So all $`\bar x_n`$ are below any prescribed bound if $`\eta`$ is small.

*Nested intervals.* Fix a small $`\varepsilon\gt 0`$, then $`\eta`$ so small that $`\bar x_n\le\varepsilon`$ for all $`n`$. We construct compact intervals $`I_0\supset I_1\supset\dots`$ such that for $`\theta\in I_n`$ the solution has states of types $`0,\dots,n`$ at $`t_0\lt \dots\lt t_n`$,
$`|\theta_i-u_i|\le\varepsilon\gamma_i`$ for $`i\le n`$, and $`\theta_n`$ maps the two end points of $`I_n`$ to the two end points of $`[u_n-\varepsilon\gamma_n,u_n+\varepsilon\gamma_n]`$. $`I_0`$ is this interval for $`n=0`$. Given $`I_n`$, Lemma 3.1 applies on $`I_n`$, $`\theta_{n+1}`$ is continuous there, and at the end points

```math
|\theta_{n+1}-u_{n+1}|\ge|\mathcal K'(u_n)|\varepsilon\gamma_n-C\varepsilon^2=\mu\varepsilon\gamma_{n+1}-C\varepsilon^2\gt \varepsilon\gamma_{n+1},
```

with opposite signs of $`\theta_{n+1}-u_{n+1}`$ at the two ends. By the intermediate value theorem $`I_n`$ contains a compact interval $`I_{n+1}`$ on which $`|\theta_{n+1}-u_{n+1}|\le\varepsilon\gamma_{n+1}`$ and whose end points map to the end points. On it the state at $`t_{n+1}`$ has type $`n+1`$: the values
$`\theta_{n+1}`$ and $`F=O(\bar x_{n+1}^2)`$ determine $`V/\Lambda`$ up to $`C(\varepsilon+\bar x_{n+1}^2)\le\varepsilon_1`$, because $`V_{a}`$ is there the larger root $`(\sqrt{V_m}+\sqrt{V_b})^2+O(\bar x_{n+1}^2)`$ of the constraint, by $`V_a\gt V_m+V_b`$ (from $`\sqrt{V_a}=\sqrt{V_m}+\sqrt{V_b}+O(\bar x^2)`$).
Take $`\theta\in\bigcap I_n`$. This solution has states of all types, at times $`t_0\lt t_1\lt \dots`$. Let $`T_{n+1}`$ be the time $`T`$ of Lemma 3.1 between $`t_n`$ and $`t_{n+1}`$.

*Sharp closeness.* As $`|\mathcal K(\theta_n)-\mathcal K(u_n)|\ge(|\mathcal K'(u_n)|-C\varepsilon)|\theta_n-u_n|`$, item 1 gives with $`\Delta_n=|\theta_n-u_n|/\gamma_n`$ the inequality $`\Delta_n\le\mu_1^{-1}(\Delta_{n+1}+C\bar x_n^2)`$, where $`1\lt \mu_1\lt \mu`$. Since $`\Delta_n\le\varepsilon`$ for all $`n`$, iteration gives

```math
|\theta_n-u_n|\le C\sum_{l\ge0}\mu_1^{-l}\,\bar x_{n+l}^2\le C\bar x_n^2 . \tag{3.6}
```

The last step uses $`\bar x_{n+l}^2\le Ce^{-D_{n+l-1}}\le Ce^{-D_n}\le C\bar x_n^2`$ for $`l\ge1`$.

### 3.3 Proof of Theorem 1

*(a).* Let $`t\in[T_n,T_{n+1}]`$, $`n\ge1`$. Write $`m=m_n`$ and let $`a,b`$ be the other two indices, as in the transition from $`t_n`$ to $`t_{n+1}`$. We may assume $`y_{\max}(t)\le\eta_1\Lambda(t)`$ with a small $`\eta_1`$, since otherwise (3.1) holds with a large $`C`$. First,

```math
\int_t^{t_{n+1}}|V_i'|ds\le Cy_{\max}(t)^2/\Lambda(t)\qquad(i=a,b). \tag{3.7}
```

For $`t\ge t_n`$ this is item 3. For $`t\in[T_n,t_n]`$ the indices $`a,b`$ are $`\beta_n`$ and $`k_n`$. In the transition from $`t_{n-1}`$ to $`t_n`$ the axis $`\beta_n`$ is the bouncing one, and $`k_n`$ is the axis called $`b`$ there. On $`[T_n,t_n]`$ the products decay by (3.3), $`y_{k_n}`$ decays exponentially, and $`y_{\beta_n}`$ decays exponentially (Stages II and III: $`Y\le0`$ after $`T_n`$ and $`Y\le-\kappa_0/2`$ after a bounded time).
So $`\int_t^{t_n}|V_i'|\le Cy_{\max}(t)^2/\Lambda`$. The rest $`\int_{t_n}^{t_{n+1}}`$ is at most $`C`$ times the sum of the products and of $`y_{\beta_n}^2+y_{k_n}^2`$ at $`t_n`$, which is not larger than at $`t`$ up to $`C`$. This proves (3.7).
Next we compare $`V_a/V_b`$ at $`t_{n+1}`$ with its ideal value, up to an error in $`\bar x_{n+1}`$ and not only in $`\bar x_n`$. At $`t_{n+1}`$ we have $`V_m=V_a+V_b-\sqrt{4V_aV_b-F(z)}`$ with $`0\le F(z)\le C\bar x_{n+1}^2\Lambda^2`$ and $`V_a\gt V_b`$ (Stage III), so $`\sqrt{V_m}=\sqrt{V_a}-\sqrt{V_b}+O(\bar x_{n+1}^2\sqrt\Lambda)`$, that is

```math
\sqrt{V_a/V_b}=1+\sqrt{V_m/V_b}+O(\bar x_{n+1}^2)\quad\text{at }t_{n+1}.
```

Here $`\sqrt{V_m/V_b}`$ is $`\theta_{n+1}`$ or $`1/\theta_{n+1}`$, so by (3.6) for $`n+1`$ it equals $`(v^{(n+1)}_m/v^{(n+1)}_b)^{1/2}`$ up to $`C\bar x_{n+1}^2`$. The ideal state satisfies $`(v^{(n+1)}_a/v^{(n+1)}_b)^{1/2}=1+(v^{(n+1)}_m/v^{(n+1)}_b)^{1/2}`$ exactly.
So $`V_a/V_b`$ at $`t_{n+1}`$ equals $`v^{(n+1)}_a/v^{(n+1)}_b=v^{(n)}_a/v^{(n)}_b`$ up to $`C\bar x_{n+1}^2`$. By the proof of item 2, $`\bar x_{n+1}^2\le C(y_ay_m+y_b^2)(t)/\Lambda(t)^2\le Cy_{\max}(t)^2/\Lambda(t)^2`$, since the product decreases and $`y_b`$ decreases up to constants.
With (3.7) the ratio $`V_a/V_b`$ at $`t`$ is $`v^{(n)}_a/v^{(n)}_b+O(y_{\max}^2/\Lambda^2)`$. Finally the constraint $`G(V)=F=O(y_{\max}^2)`$ determines the third component. On $`[t_n,T_{n+1}]`$ we have $`Y\ge0`$, so $`\sqrt{V_m}=\sqrt{V_a}+\sqrt{V_b}+O(y_{\max}^2/\Lambda^{3/2})`$. On $`[T_n,t_n]`$ the transition before has $`V_{\beta_n}=(\sqrt{V_{m_n}}-\sqrt{V_{k_n}})^2+O(y_{\max}^2/\Lambda)`$ by Stage III, where $`V_{m_n}\gt V_{k_n}`$,
which is the same relation $`\sqrt{V_{m_n}}=\sqrt{V_{\beta_n}}+\sqrt{V_{k_n}}+O(y_{\max}^2/\Lambda^{3/2})`$. This proves (3.1).

*(b).* The first two claims are the definition of $`t_n`$ and (3.5). At $`T_n`$ use item 4. By item 4 with (3.5), on $`[t_{n-1},t_n]`$ the two $`y_i`$ with $`i\neq\beta_n`$ are at most $`\bar x_{n-1}\Lambda(t_{n-1})\le C\bar x_{n-1}\Lambda(t)`$, which tends to $`0`$ relative to $`\Lambda`$. The last claim follows from item 3 and (3.6).

*(c).* The bounds for $`V_i`$ and $`\Lambda`$ are item 4. The squares $`y_{\beta_n}^2`$ and $`y_{k_n}^2`$ have integral at most $`C\Lambda`$ over $`[T_n,T_{n+1}]`$, by the decay just described. On $`[T_n,t_n]`$, $`y_{m_n}\le y_{\beta_n}`$. On $`[t_n,T_{n+1}]`$, $`y_{m_n}`$ grows at a rate at least $`c\Lambda`$ in Stage I, and Stage II is bounded. So $`\int y_{m_n}^2\le C\Lambda`$ too. The last claim follows from
$`T_{n+1}-t_n\ge(cD_n-C)/\Lambda(t_n)`$.

*(d).* Let $`n\in J`$ and $`\sigma(t)=\int_{T_n}^t\Lambda`$. Put $`h_i=-\log(y_i/\Lambda)`$. By (3.1), $`-2B_i=2p^{(n)}_i\Lambda+O(y_{\max}^2/\Lambda)`$, and $`|\Lambda'|\le Cy_{\max}^2`$. With (c)

```math
h_i(t)=h_i(T_n)+2p^{(n)}_i\sigma(t)+O(1)\qquad(t\in[T_n,T_{n+1}]). \tag{3.8}
```

In case (2.2), $`h_k-h_\beta=h_k(T_n)+2(p_k-r)\sigma+O(1)\ge h_k(T_n)-C\to\infty`$ by (b). This is the claim.
In the golden case put $`M_n=h_{m_n}(T_n)`$ and $`N_n=h_{k_n}(T_n)`$. Both tend to infinity. By (3.8) and $`h_m(T_{n+1})=O(1)`$, $`2\sigma(T_{n+1})=M_n/|p_m|+O(1)`$. The next rising axis is $`m_{n+1}=k_n`$ and the next third axis is $`\beta_n`$ (Section 2: the entry of $`W`$ at $`\beta_n`$ is the smallest). As $`p_k/|p_m|=\varphi`$ and $`r/|p_m|=\varphi^2`$,

```math
M_{n+1}=N_n+\varphi M_n+O(1),\qquad N_{n+1}=\varphi^2M_n+O(1).
```

So $`R_n=N_n/M_n`$ obeys $`R_{n+1}=\varphi^2/(R_n+\varphi)+o(1)`$. As $`\varphi^2-\varphi=1`$, $`|\varphi^2/(R+\varphi)-1|=|1-R|/(R+\varphi)\le|1-R|/\varphi`$, so $`R_n\to1`$. Now let $`\sigma_c=M_n/(2(r+|p_m|))`$, where $`h_\beta=h_m`$ up to $`O(1)`$. For $`\sigma\le\sigma_c`$,
$`h_k-h_\beta\ge N_n-2(r-p_k)\sigma_c-C=N_n-\frac{r-p_k}{r+|p_m|}M_n-C`$ and $`\frac{r-p_k}{r+|p_m|}=\frac{\varphi-1}{\varphi+1/\varphi}\lt 0.28`$. For $`\sigma\ge\sigma_c`$, $`h_k-h_m`$ is not smaller than at $`\sigma_c`$ up to $`O(1)`$, because $`p_k\gt 0\gt p_m`$. So $`h_k-\min(h_\beta,h_m)\to\infty`$ uniformly. $`\square`$

**Remark.** Existence of solutions that converge to a periodic Kasner cycle is in arXiv:1004.1989 (Theorem 4.2, Section 5). What is used below is the bound (3.1).

## 4. The transformed metric

**Killing field.** Let $`\xi`$ be a nonzero right-invariant field on $`G`$. It is a Killing field of $`g`$. Put $`\nu_i=\sigma_i(\xi)`$. Then

```math
d\nu_i=e_i(\nu_j\sigma_k-\nu_k\sigma_j),\qquad \lambda:=g(\xi,\xi)=\sum\nu_i^2y_i\gt 0 . \tag{4.1}
```

The vector $`\nu(x)`$ never vanishes. Define

```math
\omega=\sum_ie_i\nu_i^2V_i . \tag{4.2}
```

**Lemma 4.1.** $`\omega`$ is a twist potential of $`\xi`$, that is $`d\omega=\pm{*}(\xi^\flat\wedge d\xi^\flat)`$. Moreover

```math
\partial_\tau\omega=\sum\nu_i^2y_i(z_j+z_k-z_i),\qquad E_k\omega=2\nu_i\nu_j(V_i-V_j),\qquad E_k\lambda=2\nu_i\nu_j(z_i-z_j). \tag{4.3}
```

*Proof.* (4.3) follows from (1.1) and (4.1), for example $`E_k\omega=2e_i\nu_iV_i(e_i\nu_j)+2e_j\nu_jV_j(-e_j\nu_i)`$. For the first claim, $`\xi^\flat=\sum\nu_iy_i\sigma_i`$. The $`d\tau\wedge\sigma_i\wedge\sigma_j`$ part of $`\xi^\flat\wedge d\xi^\flat`$ is
$`\nu_iy_i\nu_jy_j(2B_i-2B_j)`$ up to sign, as $`\xi^\flat\wedge\partial_\tau\xi^\flat`$ shows. Its dual along $`\sigma_k`$ is this number times $`(a_1a_2a_3)^{-1}\cdot a_k/(a_ia_j)=1/(y_iy_j)`$, and $`2B_i-2B_j=2(V_i-V_j)`$. This is $`\pm E_k\omega`$.
The $`\sigma_1\sigma_2\sigma_3`$ part: by (4.1), $`d\xi^\flat`$ restricted to the slices has the $`\sigma_j\wedge\sigma_k`$ coefficient $`\nu_i(z_j+z_k-z_i)`$. (From $`y_kd\nu_k\wedge\sigma_k`$ comes $`z_k\nu_i\sigma_j\wedge\sigma_k`$, from $`y_jd\nu_j\wedge\sigma_j`$ comes $`z_j\nu_i\sigma_j\wedge\sigma_k`$, and $`\nu_iy_id\sigma_i=-z_i\nu_i\sigma_j\wedge\sigma_k`$.)
So the coefficient of $`\xi^\flat\wedge d\xi^\flat`$ is $`\sum_i\nu_i^2y_i(z_j+z_k-z_i)`$, and its dual is this number times $`d\tau`$, up to sign. The relative sign of the two parts is fixed by $`d({*}(\xi^\flat\wedge d\xi^\flat))=0`$, which holds in vacuum. Indeed, if the relative sign were the opposite one, then $`\partial_\tau\omega\,d\tau`$ alone would be closed, so $`\partial_\tau E_k\omega=0`$, which is false for general data. (The program confirms the sign in exact arithmetic: with a wrong
relative sign $`dF'=0`$ and the Ricci-flatness of the image metric below would fail.) $`\square`$

**The image.** Let $`h=\lambda(g-\lambda^{-1}\xi^\flat\otimes\xi^\flat)`$ be the conformal metric on the orbit space, and $`\mathcal E=\lambda+i\omega`$. The vacuum equations for a metric with a Killing field of positive norm are equivalent to (Ehlers, Geroch)

```math
\mathrm{Ric}(h)=\frac{\mathrm{Re}(d\mathcal E\otimes d\bar{\mathcal E})}{2\lambda^2},\qquad \mathcal E:(\text{orbit space},h)\to\{\mathrm{Re}\,\mathcal E\gt 0\}\ \text{is a wave map into the hyperbolic plane}, \tag{4.4}
```

together with $`g=\lambda(d\psi+A)^2+\lambda^{-1}h`$, $`dA=\pm\lambda^{-2}{*_h}d\omega`$. The map $`\mathcal E\mapsto1/\mathcal E`$ is an isometry of the half plane with metric $`|d\mathcal E|^2/\lambda^2`$. So (4.4) also holds for the same $`h`$ and $`\mathcal E'=1/\mathcal E`$, that is

```math
\lambda'=\frac{\lambda}{\lambda^2+\omega^2},\qquad\omega'=\frac{-\omega}{\lambda^2+\omega^2},\qquad g'=\lambda'(d\psi+A')^2+\lambda'^{-1}h,\qquad dA'=F':=\pm\lambda'^{-2}{*_h}d\omega'. \tag{4.5}
```

**Proposition 2.** $`g'`$ is a smooth vacuum metric on $`M'=(\tau_0,\infty)\times\mathbb R^3`$. The coordinate $`\psi`$ is a Killing coordinate, the slices $`\tau=`$ const are spacelike, and with $`A'(\partial_\tau)=0`$ the curves of constant spatial position are orthogonal to them. The lapse is
$`N'=a_1a_2a_3\sqrt{\lambda^2+\omega^2}`$.

*Proof.* $`\xi`$ generates the left translations by a one-parameter subgroup $`H`$ of $`G`$. The group $`G`$ has no compact subgroup except the trivial one, so $`H\cong\mathbb R`$, and $`H`$ is closed (the images of elliptic, parabolic and hyperbolic one-parameter groups in $`PSL(2,\mathbb R)`$ are closed, and $`H`$ is a component of the preimage).
So $`H`$ acts freely and properly, and $`\Sigma=H\backslash G`$ is a smooth surface. As $`G`$ and $`H`$ are contractible, $`\Sigma`$ is contractible, so $`\Sigma\cong\mathbb R^2`$. The orbit space is $`(\tau_0,\infty)\times\Sigma`$, with smooth Lorentz metric $`h`$. $`\lambda`$ and $`\omega`$ are $`H`$-invariant and smooth and $`\lambda\gt 0`$, so $`\lambda',\omega'`$ are smooth and $`\lambda'\gt 0`$.
$`F'`$ is closed by the wave map equation, so it has a primitive on this contractible space. The gauge $`A'(\partial_\tau)=0`$ is reached by $`A'(\tau)=A'(\tau_1)+\int_{\tau_1}^\tau F'(\partial_\tau,\cdot)`$. So $`g'`$ is smooth on $`(\tau_0,\infty)\times\mathbb R_\psi\times\Sigma`$. The $`d\tau^2`$ part of $`h`$ is $`-\lambda(a_1a_2a_3)^2`$ and $`h`$ has no mixed terms. This gives the lapse and the orthogonality. $`\square`$

**The slices.** Let $`n_i=\nu_ia_i/\sqrt\lambda`$, a unit vector, $`\mathbf S=\mathrm{diag}(B_1,B_2,B_3)`$, $`\Pi=1-nn^T`$, $`S_{nn}=n^T\mathbf Sn`$, $`\rho=\omega/\lambda`$ and

```math
\mathsf c=\frac{\rho^2-1}{\rho^2+1},\quad \mathsf s=\frac{2\rho}{\rho^2+1},\quad w=\sum n_i^2(z_j+z_k-z_i),\quad \mathsf M=\tfrac12\partial_\tau\log(\lambda^2+\omega^2)=(1-\mathsf c)S_{nn}+\tfrac12\mathsf s\,w .
```

**Lemma 4.2.** In an orthonormal frame of the slice of $`g'`$, $`N'K'`$ is the symmetric matrix

```math
\mathbf S'=(S_{nn}-\mathsf M)nn^T+\Pi\mathbf S\Pi+\mathsf M\Pi+(nU^T+Un^T),\qquad U=\mathsf cX+\mathsf sZ, \tag{4.6}
```

where $`X=\Pi\mathbf Sn`$ and $`Z=n\times\zeta`$, $`\zeta_k=n_in_j(z_i-z_j)`$. In particular $`\mathrm{tr}\,\mathbf S'=-\Lambda+\mathsf M`$.

*Proof.* As the slices have zero shift, $`N'K'=\frac12\partial_\tau`$ of the slice metric. Split along $`\partial_\psi`$ and its complement. The $`\psi\psi`$ part is $`\frac12\partial_\tau\log\lambda'=S_{nn}-\mathsf M`$, since $`\partial_\tau\lambda=2\lambda S_{nn}`$. The complement carries the metric $`\lambda'^{-1}h=(\lambda^2+\omega^2)\,g_\perp`$, which gives $`\Pi\mathbf S\Pi+\mathsf M\Pi`$.
The mixed part is $`\frac12\sqrt{\lambda'}\,F'(\partial_\tau,\cdot)`$ on unit vectors. By (4.5) for a $`g_\perp`$-unit vector $`f_1`$ with $`f_2`$ its rotation by a right angle, it equals $`\pm\frac{a_1a_2a_3}{2\lambda'}f_2(\omega')`$. For the seed the same formula holds with $`\lambda,\omega`$, and there the mixed part is $`X`$. From

```math
\frac{d\omega'}{\lambda'}=\frac{(\omega^2-\lambda^2)d\omega+2\lambda\omega\,d\lambda}{\lambda(\lambda^2+\omega^2)}=\frac{\mathsf c\,d\omega+\mathsf s\,d\lambda}{\lambda}
```

the mixed part of $`g'`$ is $`\mathsf cX+\mathsf sZ`$ with $`Z`$ obtained from $`X`$ by replacing $`\omega`$ by $`\lambda`$. By (4.3) $`\frac{a_1a_2a_3}{2\lambda}\frac{E_k\lambda}{a_k}=n_in_j(z_i-z_j)=\zeta_k`$, and $`\frac{a_1a_2a_3}{2\lambda}\frac{E_k\omega}{a_k}=n_in_j(B_i-B_j)`$, whose cross product with $`n`$ is $`\pm X`$. The formula for $`\mathsf M`$ follows from (4.3). (The signs are confirmed in exact arithmetic by the program.) $`\square`$

All entries of $`\mathbf S'/\Lambda`$ are bounded when $`y_{\max}/\Lambda`$ is bounded. Also $`|S_{nn}|\le\max|B_i|`$, $`|w|\le3y_{\max}`$ and $`|Z|\le2y_{\max}`$.

## 5. The spike

For $`n\ge1`$ let

```math
\mathsf c_n(x)=\sum_ie_i\nu_i(x)^2v^{(n)}_i,\qquad S_n=\{x\in G:\mathsf c_n(x)=0\}.
```

These functions and sets are invariant under $`H`$, so they descend to $`\Sigma`$. We write $`S=S_j`$, with $`j`$ from Section 2, and $`S_n=S`$ for $`n\in J`$. Let

```math
S^\circ=\{x\in S:\ \nu_1\nu_2\nu_3\ne0,\ \mathsf c_i(x)\neq0\text{ for all }i\text{ with }v^{(i)}\ne v^{(j)}\}.
```

**Lemma 5.1.** $`S`$ is empty or a closed smooth embedded surface, $`d\mathsf c_j\ne0`$ on $`S`$, and $`S^\circ`$ is relatively open. $`\xi`$ can be chosen such that $`S^\circ\neq\emptyset`$. For $`n\in J`$, $`v^{(n\pm1)}\neq v^{(n)}`$.

*Proof.* As in (4.3), $`E_k\mathsf c_j=2\nu_i\nu_j(v_i-v_j)`$ (cyclic $`i,j,k`$, $`v=v^{(j)}`$). The three entries of $`v`$ are different, so $`d\mathsf c_j=0`$ only if at most one $`\nu_i`$ is not zero, and then $`\mathsf c_j=\pm\nu_i^2v_i\ne0`$. A right-invariant field has any prescribed nonzero value $`\nu(x_0)`$ at a point $`x_0`$. The linear forms
$`\sum e_iN_iv^{(i')}_i`$ for the finitely many different vectors $`v^{(i')}`$, all with entry sum $`2`$, are pairwise independent. The set $`\{N\in(0,\infty)^3:N_1v_1+N_2v_2=N_3v_3\}`$ is an open part of a plane, and the zero sets of the other forms cut it in finitely many lines. Take $`N`$ outside them and $`\nu_i=\sqrt{N_i}`$. The last claim holds because the largest entries have different indices. $`\square`$

Here the signs $`e=(1,1,-1)`$ matter. For Bianchi IX all $`e_i=1`$, $`\omega\ge c\Lambda`$, and there is no such surface.

**Lemma 5.2.** Let $`t\in[T_n,T_{n+1}]`$ and $`\epsilon=y_{\max}(t)/\Lambda(t)`$.
(a) If $`\mathsf c_n(x)\ne0`$, then $`|\rho|\ge(|\mathsf c_n(x)|-C|\nu|^2\epsilon^2)/(|\nu|^2\epsilon)`$.
(b) If $`\mathsf c_n(x)=0`$ and $`\nu_1\nu_2\nu_3\neq0`$, then $`|\rho|\le C\,|\nu|^2\epsilon/\min\nu_i^2`$.

*Proof.* By (3.1) $`|\omega-\Lambda\mathsf c_n|\le C|\nu|^2\Lambda\epsilon^2`$, and $`\min\nu_i^2\,y_{\max}\le\lambda\le|\nu|^2y_{\max}`$. $`\square`$

This is the point of the construction. On $`S`$ the potential is quadratically small in the wall heights, while the norm is only linearly small. The surface $`S`$ is fixed, and (b) holds in every epoch $`n\in J`$.

**Theorem 3.** Let "exponents" mean the eigenvalues of $`\mathbf S'/\mathrm{tr}\,\mathbf S'`$, and let $`\mathrm{dist}`$ be the distance of unordered triples.

(a) Let $`x\in G\setminus S_n`$ for all $`n`$ in an infinite set $`\mathcal N`$. If $`n\in\mathcal N`$, $`s_n\in[T_n,T_{n+1}]`$ and $`y_{\max}(s_n)/\Lambda(s_n)\to0`$, then the exponents at $`(s_n,x)`$ have distance to $`p^{(n)}`$ tending to $`0`$. More precisely $`\mathbf S'/\Lambda+\mathrm{diag}(p^{(n)})\to0`$.

(b) Let $`x\in S^\circ`$ and $`\varepsilon\gt 0`$. For all large $`n\in J`$ there are times $`T_n\lt t_n^-\lt t_n^+\lt T_{n+1}`$ such that the exponents at $`x`$ have distance at most $`C\sqrt\varepsilon`$ from $`p^{(n-1)}`$ on all of $`[t_{n-1},t_n^-]`$, and at most $`C\sqrt\varepsilon`$ from $`p^{(n+1)}`$ on all of $`[t_n^+,t_{n+1}]`$. On $`[t_n^-,t_n^+]`$ we have $`y_{\max}/\Lambda\to0`$
uniformly as $`n\to\infty`$, so there (a) applies to the neighbours.

(c) In (b), let $`q=\sum_in_i^2p^{(n)}_i`$. On $`[T_n,T_{n+1}]`$ the exponent along the third axis, that is the diagonal entry $`k_n`$ of $`\mathbf S'/\mathrm{tr}\mathbf S'`$, equals $`(p_k+2q)/(1+2q)+o(1)`$ wherever $`y_{\max}/\Lambda\to0`$. This is strictly increasing in $`q`$, and $`q`$ goes from $`r+O(\varepsilon)`$ at $`t_n^-`$ to $`p_m+O(\varepsilon)`$ at $`t_n^+`$. So $`p^{(n-1)}`$ and $`p^{(n+1)}`$ are different states, with different
exponents along the third axis, and the transition is real for every orbit. The sum of the squares of the exponents tends to $`1`$ all through the crossing.

*Proof.* (a) By Lemma 5.2 $`|\rho|\to\infty`$, so $`\mathsf c\to1`$, $`\mathsf s\to0`$, $`\mathsf M/\Lambda\to0`$ and $`U/\Lambda-X/\Lambda\to0`$. The matrix (4.6) with $`\mathsf M=0`$, $`U=X`$ is $`\mathbf S`$. By (3.1) $`\mathbf S/\Lambda\to-\mathrm{diag}(p^{(n)})`$.

(b) Let $`\beta=\beta_n`$, $`m=m_n`$, $`k=k_n`$. Put $`t_n^-=\inf\{t\ge T_n:n_\beta^2\le1-\varepsilon\}`$ and $`t_n^+=\sup\{t\le T_{n+1}:n_m^2\le1-\varepsilon\}`$. As all $`\nu_i\ne0`$, Theorem 1(b) gives $`n_\beta^2\to1`$ at $`T_n`$ and (for $`n+1`$, where $`\beta_{n+1}=m`$) $`n_m^2\to1`$ at $`T_{n+1}`$. So for large $`n`$ both times exist and lie inside, and $`t_n^-\lt t_n^+`$, because $`n_m^2\le\varepsilon`$ on $`[T_n,t_n^-]`$.
Next, $`y_{\max}/\Lambda\to0`$ uniformly on $`[t_n^-,t_n^+]`$. To see this let $`\delta\gt 0`$. By the proof of Theorem 1, $`y_\beta/\Lambda`$ and $`y_k/\Lambda`$ decay exponentially in $`\int\Lambda`$ after $`T_n`$, up to constants, $`y_m\le y_\beta`$ on $`[T_n,t_n]`$, and on $`[t_n,T_{n+1}]`$ $`y_m/\Lambda`$ decays exponentially backward from $`T_{n+1}`$.
So the set of $`t\in[T_n,T_{n+1}]`$ with $`y_{\max}\ge\delta\Lambda`$ lies within $`\int\Lambda`$-distance $`C_\delta`$ of $`T_n`$ or of $`T_{n+1}`$. In the first part the ratios $`y_i/y_\beta`$, $`i\ne\beta`$, tend to $`0`$, since they do so at $`T_n`$ and change by bounded factors. So $`n_\beta^2\to1`$ there, and for large $`n`$ this part lies before $`t_n^-`$. In the same way $`n_m^2\to1`$ in the second part, and it lies after $`t_n^+`$.

Suppose the first claim is false. Then there are $`n\to\infty`$ in $`J`$ and $`s_n\in[t_{n-1},t_n^-]`$ with distance larger than $`C_0\sqrt\varepsilon`$, where $`C_0`$ is chosen at the end. Pass to a subsequence such that one of three cases holds.

*Case 1: $`y_{\max}/\Lambda\to0`$ and $`s_n\le T_n`$.* As $`x\notin S_{n-1}`$ (Lemma 5.1 and the definition of $`S^\circ`$), part (a) for $`n-1`$ gives the limit $`p^{(n-1)}`$.

*Case 2: $`y_{\max}/\Lambda\to0`$ and $`s_n\ge T_n`$.* Then $`\rho\to0`$ by Lemma 5.2(b), $`\mathsf c\to-1`$, $`\mathsf s\to0`$, and $`n_\beta^2\ge1-\varepsilon`$. So up to an error $`C\sqrt\varepsilon+o(1)`$ in $`\mathbf S'/\Lambda`$ we may put $`n=\pm e_\beta`$ (the unit vector of the axis $`\beta`$), $`X=0`$, $`Z=0`$, $`\mathsf M=2B_\beta`$. Then $`\mathbf S'=\mathrm{diag}`$ with entries $`-B_\beta`$ at $`\beta`$ and $`B_i+2B_\beta`$ at the others. With $`B_i=-\Lambda p_i`$, $`p=p^{(n)}`$, $`r=p_\beta`$,
the normalised entries are $`-r/(1+2r)`$ and $`(p_i+2r)/(1+2r)`$. By Section 2 this is $`p^{(n-1)}`$.

*Case 3: $`y_{\max}/\Lambda\ge\delta\gt 0`$.* By Theorem 1(b) the two $`y_i`$ with $`i\neq\beta`$ are $`o(\Lambda)`$, so $`y_\beta\ge\delta\Lambda`$ and $`n\to e_\beta`$ up to sign, $`X\to0`$, $`Z\to0`$ relative to $`\Lambda`$. Let $`a,b`$ be the other two indices. By Theorem 1(b) $`V_a:V_b=v^{(n)}_a:v^{(n)}_b+o(1)`$. Let $`V^\pm`$ be as in (1.5) for these $`V_a,V_b`$. Then $`(V^+,V_a,V_b)`$ is proportional to $`v^{(n)}`$ up to $`o(\Lambda)`$ and $`y_\beta^2=(V^--V_\beta)(V_\beta-V^+)+o(\Lambda^2)`$.
As $`\mathsf c_n(x)=0`$,

```math
\omega=\sum e_i\nu_i^2V_i=e_\beta\nu_\beta^2(V_\beta-V^+)+o(\Lambda),\qquad\lambda=\nu_\beta^2y_\beta+o(\Lambda),
```

```math
\lambda^2+\omega^2=\nu_\beta^4\big[(V^--V_\beta)(V_\beta-V^+)+(V_\beta-V^+)^2\big]+o(\Lambda^2)=\nu_\beta^4(V_\beta-V^+)(V^--V^+)+o(\Lambda^2).
```

The factor $`V_\beta-V^+`$ is at least $`y_\beta^2/(V^--V^+)-o(\Lambda)\ge c\delta^2\Lambda`$. The derivative $`\frac12\partial_\tau(\lambda^2+\omega^2)=\lambda^2(2S_{nn})+\omega\lambda w`$, with $`S_{nn}=B_\beta+o(\Lambda)`$ and $`w=-e_\beta y_\beta+o(\Lambda)`$, equals up to $`o(\Lambda^3)`$ the derivative of the last expression along (1.5), where $`V_\beta'=-y_\beta^2`$. So

```math
\mathsf M=-\frac{y_\beta^2}{2(V_\beta-V^+)}+o(\Lambda)=-\tfrac12(V^--V_\beta)+o(\Lambda).
```

So $`\mathbf S'`$ is diagonal up to $`o(\Lambda)`$ with entries $`B_\beta-\mathsf M=\frac12(V_\beta-V_a-V_b)+\frac12(V^--V_\beta)=\frac12(V^--V_a-V_b)`$ at $`\beta`$ and $`B_a+\mathsf M=\frac12(V_a-V_\beta-V_b)-\frac12(V^--V_\beta)=\frac12(V_a-V^--V_b)`$ at $`a`$, and the same with $`a,b`$ exchanged. These are the values $`B_i`$ of the Kasner state $`(V^-,V_a,V_b)`$ before the bounce, whose exponents are $`p^{(n-1)}`$.

The eigenvalues of symmetric matrices are Lipschitz functions of the matrix, and $`|\mathrm{tr}\,\mathbf S'|\ge c\Lambda`$ in all three cases. So in all cases the distance is at most $`C\sqrt\varepsilon+o(1)`$. This is a contradiction if $`C_0`$ is large. The claim on $`[t_n^+,t_{n+1}]`$ is proved in the same way, with $`m`$ in place of $`\beta`$ and $`n+1`$ in place of $`n-1`$. In Case 2, $`q=p_m`$ and the normalised entries $`-p_m/(1+2p_m)`$, $`(p_i+2p_m)/(1+2p_m)`$ are $`p^{(n+1)}`$ by (2.1).
In Case 3 the bounce of the axis $`m`$ starts from the state $`v^{(n)}`$, so $`\omega=e_m\nu_m^2(V_m-V^-)+o(\Lambda)`$, $`\lambda^2+\omega^2=\nu_m^4(V^--V_m)(V^--V^+)+o(\Lambda^2)`$ and $`\mathsf M=\frac12(V_m-V^+)+o(\Lambda)`$. The entries are $`\frac12(V^+-V_a-V_b)`$ and $`\frac12(V_a-V^+-V_b)`$, which are the values of the Kasner state after the bounce, $`p^{(n+1)}`$. Case 1 uses $`x\notin S_{n+1}`$.

(c) Let $`y_{\max}/\Lambda\to0`$ and $`\rho\to0`$. Then $`\mathbf S'\to(-S_{nn})nn^T+\Pi\mathbf S\Pi+2S_{nn}\Pi-(nX^T+Xn^T)`$, with $`S_{nn}=-\Lambda q+o(\Lambda)`$. By Theorem 1(d), $`n_k\to0`$, so the third axis is an eigendirection in the limit, with entry $`B_k+2S_{nn}=-\Lambda(p_k+2q)`$, and $`\mathrm{tr}\,\mathbf S'=-\Lambda(1+2q)`$, $`1+2q\ge1/3`$. The derivative of $`(p_k+2q)/(1+2q)`$ is $`2(1-p_k)/(1+2q)^2\gt 0`$.
At $`t_n^-`$, $`n_\beta^2=1-\varepsilon`$, and at $`t_n^+`$, $`n_m^2=1-\varepsilon`$. This gives the values of $`q`$. In the plane of $`\beta,m`$ the matrix $`-\mathbf S'/\Lambda`$ has in the basis ($`n`$, normal of $`n`$) the entries $`-q`$, $`r+p_m+q`$ on the diagonal and $`\pm x`$ off it, $`x^2=(r-q)(q-p_m)`$. Its trace is $`r+p_m`$ and its determinant is
$`-q(r+p_m+q)-x^2=rp_m-2q(r+p_m)`$. So the sum of the squares of all three eigenvalues is $`(r+p_m)^2-2rp_m+4q(r+p_m)+(p_k+2q)^2=\sum p_i^2+4q\sum p_i+4q^2=(1+2q)^2`$. $`\square`$

**Reading.** Between $`t_{n-1}`$ and $`t_{n+1}`$ a neighbour shows $`p^{(n-1)}\to p^{(n)}\to p^{(n+1)}`$, two bounces, at $`T_n`$ and $`T_{n+1}`$. The centre shows only one transition, $`p^{(n-1)}\to p^{(n+1)}`$, near $`t_n`$, at a time when the neighbours are quiet. This happens for all large $`n\in J`$, always at the same points $`x\in S^\circ`$. A point near $`S^\circ`$ but off $`S`$ takes part only in finitely many of these transitions,
by (a). Not every bounce time belongs to a spike transition. For $`n\lt i\lt n+P`$ with $`n\in J`$ we have $`v^{(i)}\ne v^{(n)}`$, because a state determines all later ones and $`P`$ is the least period. So $`x\notin S_i`$, and by (a) the centre passes through the epochs
$`p^{(n+1)},p^{(n+2)},\dots,p^{(n+P-1)}`$ together with its neighbours, with $`P-2`$ ordinary bounces, at $`T_{n+2},\dots,T_{n+P-1}`$, before the next spike transition. The three states $`p^{(n-1)},p^{(n)},p^{(n+1)}`$ are different, so $`P\ge3`$. The spike is transient and recurring. For the orbit $`1+\sqrt2,\sqrt2,1+\sqrt2,\dots`$ and $`u_n=\sqrt2`$, the unordered exponents of the centre are those of $`1+\sqrt2`$, $`(-0.2612..,0.3694..,0.8918..)`$, on both sides of the crossing, with exchanged axes, and those of the neighbours are $`(-0.3203..,0.5469..,0.7734..)`$.

## 6. Limits of the metric, gradients, inhomogeneity

Let $`K_1=R_{abcd}R^{abcd}`$, $`K_2=\frac12\epsilon^{abcd}R_{abef}R_{cd}{}^{ef}`$ for $`g'`$, and

```math
\mathcal G=\frac{|\mathrm{grad}_{\text{slice}}K_2|}{|\mathrm{tr}K'|^5}.
```

$`\mathcal G`$ does not change under constant rescaling of the metric.

**Lemma 6.1 (limits).** Fix $`x\in G`$ and $`s_l\to\infty`$. Pass to a subsequence such that $`V/\Lambda\to V^*`$, $`z/\Lambda\to z^*`$, $`n\to n^*`$, $`\rho\to\rho^*\in[-\infty,\infty]`$ at $`(s_l,x)`$. Let $`\ell=N'/\Lambda`$ at $`(s_l,x)`$. Then the metrics $`\ell^{-2}g'`$ near the event $`(s_l,x)`$, in suitable coordinates, converge in $`C^\infty`$ on compact sets, and the slices converge to slices. The limit is, up to a constant factor, the
image (4.5) of the limit seed $`\hat g=-(\prod\hat y_i)ds^2+\sum\hat y_i\hat\sigma_i^2`$ with respect to the limit Killing field $`\hat\xi`$, if $`\rho^*`$ is finite, and it is $`\hat g`$ itself if $`\rho^*=\pm\infty`$. Here $`\hat y(0)=(1,1,1)`$, the data at $`s=0`$ are $`V^*,z^*`$, $`d\hat\sigma_i=-z_i^*\hat\sigma_j\wedge\hat\sigma_k`$, and $`\hat\xi`$ has the components $`n^*`$ at the base point.

*Proof.* Write $`L=\Lambda(s_l)`$, and let all $`a_i`$, $`\lambda`$ without argument be taken at $`(s_l,x)`$. Put $`\tau=s_l+s/L`$, $`\delta_k=a_ia_j/L`$, $`\hat E_k=\delta_kE_k`$, and use the chart $`X\mapsto x\exp(\sum X_k\hat E_k)`$ of $`G`$. The structure constants of $`\hat E_i`$ are $`e_k\delta_i\delta_j/\delta_k=z_k/L`$. They converge. The dual forms $`\hat\sigma_k=\sigma_k/\delta_k`$ are in this chart
$`\sum_{r\ge0}(-\mathrm{ad}_X)^r/(r+1)!`$ applied to $`dX`$, a series in the structure constants and $`X`$ that converges uniformly with all derivatives on compact sets. The functions $`V/L`$ and $`\hat y_i=y_i(\tau)/y_i(s_l)`$ solve a polynomial system in $`s`$ whose coefficients $`z_i/L`$ converge. So they converge with all derivatives on a fixed interval around $`s=0`$.
With $`\Omega=a_1a_2a_3/L`$ we get $`a_i\delta_i=\Omega`$ and $`g=\Omega^2[-(\prod\hat y_i)ds^2+\sum\hat y_i\hat\sigma_i^2]`$.

Put $`\hat\nu_i=\nu_ia_i/\sqrt\lambda`$. Then (4.1) reads $`d\hat\nu_i=(z_i/L)(\hat\nu_j\hat\sigma_k-\hat\nu_k\hat\sigma_j)`$ with $`\hat\nu(0)=n`$. So $`\hat\nu`$ converges. Also $`\lambda(\tau,\cdot)/\lambda=\sum\hat\nu_i^2\hat y_i=:\hat\lambda`$, $`\xi=(\sqrt\lambda/\Omega)\sum\hat\nu_i\hat E_i`$, and by (4.3) $`\hat E_k(\omega/\lambda)=2\hat\nu_i\hat\nu_j(V_i-V_j)/L`$, $`\partial_s(\omega/\lambda)=\sum\hat\nu_i^2\hat y_i(z_j+z_k-z_i)/L`$. So $`\hat\lambda`$
and $`\hat\omega-\rho:=\omega(\tau,\cdot)/\lambda-\rho`$ converge with all derivatives.

If $`\rho^*`$ is finite, $`\hat\lambda+i\hat\omega`$ converges to a function with positive real part. By (4.5), with $`\psi=\lambda^{3/2}\Omega\hat\psi`$, $`g'`$ is $`(\lambda\Omega)^2`$ times the image of the scaled seed with respect to $`\sum\hat\nu_i\hat E_i`$ and $`\hat\lambda+i\hat\omega`$. The form $`F'`$ of the scaled data converges, and so does its primitive given by the homotopy formula on a ball of a local cross-section of
the flow of $`\hat\xi`$ (two gauges differ by a change of $`\hat\psi`$ that does not move the slices). Here $`\ell=\lambda\Omega\sqrt{1+\rho^2}`$, a bounded multiple of $`\lambda\Omega`$ with a limit ratio.
If $`\rho^*=\pm\infty`$, put $`\omega_0=\omega(s_l,x)`$ and $`\tilde{\mathcal E}=(\mathcal E-i\omega_0)/\lambda`$, which converges. Then $`\frac{\omega_0^2}{\lambda}\big(\frac1{\mathcal E}-\frac1{i\omega_0}\big)=\tilde{\mathcal E}\,\frac{i\omega_0}{i\omega_0+\lambda\tilde{\mathcal E}}\to\lim\tilde{\mathcal E}`$. An additive imaginary constant and a positive factor in $`\mathcal E'`$ do not change the metric except for a constant factor and a rescaling of $`\psi`$. So the limit has the same $`h`$ and the same Ernst potential as the limit seed,
and it is the limit seed. The scale is $`|\omega_0|\Omega=\ell(1+o(1))`$. $`\square`$

So $`\ell^4K_1`$, $`\ell^4K_2`$, their scaled derivatives, $`\ell\,\mathrm{tr}K'`$ and, if the limit of the last is not zero, $`\mathcal G`$ converge to the values of the limit metric at its base point.

**Lemma 6.2.** At a bounce, that is with $`y_a=y_b=0`$, and with $`n=\pm e_m`$ and $`\omega=\pm\nu_m^2(V_m-V_0)`$ for some $`V_0\in[-\infty,\infty]`$, one has $`\mathrm{tr}\,\mathbf S'\le-\frac12(V_a+V_b+V^+)\lt 0`$.

*Proof.* Let $`V=V_m`$, $`\mathsf g=V^-+V^+-2V`$, $`y^2=(V^--V)(V-V^+)`$ and $`\alpha=V_0-V`$. By (1.5) $`\lambda^2+\omega^2=\nu_m^4(y^2+\alpha^2)`$ and $`\mathsf M=\frac12y^2(2\alpha-\mathsf g)/(y^2+\alpha^2)`$, because $`\frac{d}{dV}(y^2+\alpha^2)=\mathsf g-2\alpha`$ and $`V'=-y^2`$. The maximum $`\mu`$ of $`(2\alpha-\mathsf g)/(y^2+\alpha^2)`$ over real $`\alpha`$ is the larger number for which $`\mu\alpha^2-2\alpha+\mu y^2+\mathsf g`$ has a double root, so
$`\mu(\mu y^2+\mathsf g)=1`$ and $`\mu y^2=\frac12(-\mathsf g+\sqrt{\mathsf g^2+4y^2})`$. As $`\mathsf g^2+4y^2=(V^--V^+)^2`$, we get $`\mathsf M\le\frac14(-\mathsf g+V^--V^+)=\frac12(V-V^+)`$. For $`V_0=\pm\infty`$, $`\mathsf M=0`$. Then $`\mathrm{tr}\,\mathbf S'=-\Lambda+\mathsf M\le-\frac12(V+V_a+V_b)+\frac12(V-V^+)`$. $`\square`$

**The explicit spike metric.** Let $`r,p_m,p_k`$ be the exponents (2.2) or those of the golden case, $`N\in(0,1)`$, $`E_\beta=e^{-2rs}`$, $`E_m=e^{-2p_ms}`$, $`E_k=e^{-2p_ks}`$,

```math
\lambda=NE_\beta+(1-N)E_m,\quad w=2\sqrt{N(1-N)}\,(r-p_m),\quad F=\lambda^2+w^2z^2,\quad A=wz^2\,\partial_s\log\lambda+\frac{w\,E_\beta E_m}{2(r+p_m)},
```

```math
g_{\rm spike}=\frac{\lambda}{F}(dx+A\,dy)^2+F\Big(-e^{-2s}ds^2+\frac{E_\beta E_m}{\lambda}dy^2+E_kdz^2\Big). \tag{6.1}
```

This is the image (4.5) of the Kasner metric $`-e^{-2s}ds^2+E_\beta dX_\beta^2+E_mdX_m^2+E_kdX_k^2`$ with respect to the constant field $`\sqrt N\partial_\beta+\sqrt{1-N}\partial_m`$, with $`\hat\omega=wz`$, $`z=X_k`$. Indeed the orbit metric is $`h=\lambda(-e^{-2s}ds^2+E_kdz^2)+E_\beta E_mdy^2`$, and $`\partial_s^2\log\lambda=w^2E_\beta E_m/\lambda^2`$ shows that $`A`$ solves $`dA=\pm\lambda'^{-2}{*_h}d\omega'`$.
It belongs to the known class of exact spike solutions obtained from Kasner seeds.

**Lemma 6.3.** At the centre $`z=0`$, $`s=0`$ of (6.1): $`\mathrm{tr}K'=-(1+2q)`$ with $`q=Nr+(1-N)p_m`$, $`K_2=0`$, $`\partial_zK_1=0`$,

```math
\mathcal G=\mathcal G_*(N):=\frac{32\,w\,|Q(N)|}{(1+2q)^5},
```

```math
Q(N)=N^2(108p_m^4+108p_m^3r-36p_m^3-108p_m^2r-72p_m^2-36p_mr+36p_m+36r)
```

```math
\qquad+N(-129p_m^4-87p_m^3r+57p_m^3+87p_m^2r)+21p_m^4+13p_m^3+2p_m^2 .
```

Moreover $`Q(0)=p_m^2(3p_m+1)(7p_m+2)\ne0`$, and $`\partial_sK_1\to64p_m^2(3p_m+1)(2p_m+1)^2\gt 0`$ as $`N\to0`$. So for all small $`N\gt 0`$ we have $`\mathcal G_*(N)\gt 0`$ and $`dK_1\wedge dK_2\ne0`$ at the centre.

*Proof.* The trace is Theorem 3(c). The invariants are found from the $`3`$-jet of (6.1) at the centre. The program does this in the polynomial ring $`\mathbb Q[r,p_m,N,w]`$, with $`w^2=4N(1-N)(r-p_m)^2`$ and the Kasner relation $`r^2+rp_m+p_m^2=r+p_m`$. At the centre $`g_{zz}=1`$. As $`-1/3\lt p_m\lt 0`$, $`Q(0)=0`$ only for $`p_m=-2/7`$. This means $`2u^2-5u+2=0`$, so $`u=2`$ (or $`1/2`$), which is not on
the orbit. $`\square`$

**Theorem 4.**
(a) Let $`x\in G`$ with $`\nu_1\nu_2\nu_3\neq0`$ and $`x\notin S_n`$ for all $`n`$. Then $`\mathcal G(t,x)\to0`$ as $`t\to\infty`$. This holds for all $`x`$ in a neighbourhood of a point of $`S^\circ`$, except the points of $`S`$.
(b) Let $`x\in S^\circ`$ and $`N\in(0,1)`$. For all large $`n\in J`$ there is $`t\in(T_n,T_{n+1})`$ with $`n_\beta^2=N`$, and along all such times $`\ell^{-2}g'`$ converges near $`(t,x)`$ to a constant multiple of (6.1), and $`\mathcal G(t,x)\to\mathcal G_*(N)`$. So $`\limsup_{t\to\infty}\mathcal G(t,x)\gt 0`$.
(c) Off $`S`$ the neighbours have $`|\omega|/\lambda\to\infty`$ in the quiet part of the epochs $`n\in J`$. The region that behaves differently is $`\{|\omega|\le\lambda\}`$. For a small compact neighbourhood $`U`$ of a point of $`S^\circ`$, at the time $`t_n`$ with $`n\in J`$ this region in $`U`$ lies in the $`Cy_{\max}(t_n)/\Lambda(t_n)`$-neighbourhood of $`S`$, and this width tends to $`0`$.
(d) There is no $`\tau_1`$ such that $`\{\tau\gt \tau_1\}`$ is locally spatially homogeneous, that is such that every point has a neighbourhood with local isometries whose orbits are three-dimensional and spacelike.

*Proof.* (a) If not, there are $`s_l\to\infty`$ with $`\mathcal G\ge\delta`$, and we may assume the convergence of Lemma 6.1. If $`y_{\max}/\Lambda\to0`$, then $`|\rho|\to\infty`$ by Lemma 5.2(a), as the $`|\mathsf c_n(x)|`$ take finitely many nonzero values. The limit is the seed limit, a Kasner metric with its standard slices, where $`\mathrm{tr}K'\neq0`$ and $`K_2`$ is constant on slices. So $`\mathcal G\to0`$. If $`y_{\max}/\Lambda\ge c`$, we are in a bounce, and by Theorem 1(b) $`z^*`$ has
one nonzero entry, say at $`m`$, and $`n^*=\pm e_m`$. Then $`\hat\nu=\pm e_m`$ on the whole chart, by its equation. So $`\hat\lambda`$ and $`\hat\omega`$ depend only on $`s`$. The metric $`\hat h`$ and $`\hat\lambda',\hat\omega'`$ are invariant under the group generated by the right-invariant fields of the limit group, which commute with $`\hat\xi`$ (it is central). So $`K_1,K_2`$ depend only on $`s`$. (They are determined by $`\hat h`$, $`\hat\lambda'`$, $`\hat\omega'`$.)
$`\mathrm{tr}K'\ne0`$ by Lemma 6.2, or by $`\mathrm{tr}\,\mathbf S=-\Lambda`$ if $`\rho^*=\pm\infty`$. So again $`\mathcal G\to0`$. The second sentence holds because only finitely many sets $`S_n`$ are different, and a point of $`S^\circ`$ lies on no other one.

(b) $`n_\beta^2`$ is continuous, near $`1`$ at $`T_n`$ and near $`0`$ at $`T_{n+1}`$. With $`\varepsilon\lt \min(N,1-N)`$ such a time lies in $`[t_n^-,t_n^+]`$, so $`y_{\max}/\Lambda\to0`$ by Theorem 3(b). So $`V^*=v^{(j)}`$, $`z^*=0`$, $`\rho^*=0`$ by Lemma 5.2(b), and $`n^*=(\pm\sqrt N,\pm\sqrt{1-N},0)`$ on the axes $`(\beta,m,k)`$, by Theorem 1(d). The limit seed is the Kasner metric with exponents $`p^{(j)}`$, and $`\hat\xi`$ is a constant field. By (4.3) $`\hat\omega`$ is linear, with derivative $`\pm2\sqrt{N(1-N)}(r-p_m)`$
along $`X_k`$ and $`0`$ along the other axes. Signs are changed by reflections of the axes. So the limit is (6.1). Lemma 6.3 gives the value, which is positive for small $`N`$.

(c) $`\lambda\le|\nu|^2y_{\max}`$ and $`|\omega-\Lambda\mathsf c_j|\le C\Lambda(y_{\max}/\Lambda)^2`$, so $`|\omega|\le\lambda`$ implies $`|\mathsf c_j|\le Cy_{\max}/\Lambda`$, and $`d\mathsf c_j\neq0`$ on $`S`$.

(d) If all orbits are three-dimensional and spacelike, $`K_1`$ and $`K_2`$ are constant on them, so $`dK_1\wedge dK_2=0`$. By (b) and Lemma 6.3 with small fixed $`N`$ this fails at some events with arbitrarily large $`\tau`$. $`\square`$

**True spike.** Rendall and Weaver (gr-qc/0103102) call a spike *false* if it is an effect of the parametrization of the metric, and *true* if the geometry itself, seen in curvature invariants, is highly non-uniform there. In Gowdy spacetimes the inversion alone produces false spikes, because there it acts on the metric coefficients
as a change of the Killing basis. Here the inversion acts on the Ernst potential, whose imaginary part is the twist potential, and it changes the geometry. The spike of Theorem 3 is a true spike in this sense. In every late transition $`n\in J`$ the scalar invariant $`\ell^4K_2`$ of the metric near the centre converges to that of (6.1), which is $`0`$ on the surface $`z=0`$ and has
a non-zero $`z`$-derivative there for small $`N`$ (Lemma 6.3), while on the neighbouring timelines the rescaled metric converges to a Kasner metric, for which $`K_2=0`$. The non-uniformity is therefore one of a scalar invariant, not of a parametrization.

## 7. The singularity

**Lemma 7.1.** Let $`f\gt 0`$ with $`f'\le-c\Lambda f`$ on $`[s,\infty)`$, $`s\geq t_1`$, and let $`q\ge0`$. Then $`\int_s^\infty f\Lambda^{-q}dt\le C_{c,q}f(s)\Lambda(s)^{-q-1}`$.

*Proof.* Let $`\sigma(t)=\int_s^t\Lambda`$. In each interval $`[T_n,T_{n+1}]`$ the function $`\Lambda`$ falls by a bounded factor, while $`\int\Lambda\to\infty`$ (Theorem 1(c)). So $`\Lambda(t)\ge c'\Lambda(s)e^{-c\sigma(t)/(2q+2)}`$. Then $`\int f\Lambda^{-q}dt=\int f\Lambda^{-q-1}d\sigma\le C f(s)\Lambda(s)^{-q-1}\int_0^\infty e^{-c\sigma/2}d\sigma`$. $`\square`$

It applies to $`y_iy_j`$, $`a_ia_j`$ (rate $`V_k\ge c\Lambda`$) and $`a_1a_2a_3`$ (rate $`\Lambda`$). By (3.5) $`D_n`$ grows exponentially and $`\Lambda(t_n)\ge c^{\,n+1}`$, so $`y_iy_j\Lambda^{-q}\to0`$ and $`a_ia_j\Lambda^{-q}\to0`$ for every $`q`$.

**Theorem 5.**
(a) Every future-directed causal curve of $`g'`$ that is inextendible to the future converges to a point $`(\psi,\bar x)`$ of $`\mathbb R\times\Sigma=\mathbb R^3`$ as $`\tau\to\infty`$. For every compact $`B\subset\mathbb R^3`$ and every $`\delta\gt 0`$ there is $`\tau_1`$ such that every causal curve that starts in $`B`$ at a time $`\tau\geq\tau_1`$ stays within distance $`\delta`$ of its starting position. So the points of $`\mathbb R^3`$ correspond to the ideal boundary points at $`\tau=\infty`$, the tails of two different
timelines are causally disconnected at late times, and the singular boundary is spacelike.
(b) Every such curve has finite proper length to the future.
(c) On every timeline $`K_1`$ is unbounded as $`\tau\to\infty`$.

*Proof.* (a) Parametrise by $`\tau`$. The bounds below show that a causal curve on which $`\tau`$ stays bounded stays in a compact set and has an end point, so $`\tau\to\infty`$ on every inextendible curve. A causal curve of $`g'`$ satisfies

```math
\lambda'(\dot\psi+A'(\dot{\bar x}))^2+(\lambda^2+\omega^2)|\dot{\bar x}|_{g_\perp}^2\le N'^2 .
```

So $`|\dot{\bar x}|_{g_\perp}\le a_1a_2a_3`$. The horizontal lift to $`G`$ has velocity $`\sum\dot x_iE_i`$ with $`\sum a_i^2\dot x_i^2\le(a_1a_2a_3)^2`$, so $`|\dot x_i|\le a_ja_k`$. By Lemma 7.1 $`\int_{\tau}^\infty a_ja_kdt\to0`$. So the lift converges in the complete left-invariant metric $`\sum\sigma_i^2`$, and its length from $`\tau`$ on is at most a function of $`\tau`$ that tends to $`0`$.

For $`\psi`$, let the lifted curves stay in a compact set $`B'\subset G`$. Cover it by finitely many open sets on each of which some $`|\nu_l|`$ is bounded below. By the first part, a curve that starts late enough stays in one of them. There $`\lambda\ge cy_l`$ at all times. First,

```math
|\dot\psi+A'(\dot{\bar x})|\le N'/\sqrt{\lambda'}=a_1a_2a_3(\lambda^2+\omega^2)\lambda^{-1/2}\le Ca_1a_2a_3/a_l ,
```

which is a product of two $`a_i`$ and integrable. Next, by the proof of Lemma 4.2, $`F'(\partial_\tau,E_i)=2a_iU_i(\lambda^2+\omega^2)\lambda^{-1/2}`$, where $`U`$ is bounded, so $`|F'(\partial_\tau,E_i)|\le Ca_i/a_l`$ on $`B'`$. In the gauge $`A'(\partial_\tau)=0`$ this gives $`|A'(E_i)|(t)\le C+C\int_{\tau_1}^ta_i/a_l\,ds`$, and for $`i=l`$ the integrand is $`1`$. We estimate $`\int|\dot x_iA'(E_i)|dt`$ from $`\tau\geq\tau_1`$ on.
The constant $`C`$ contributes $`C\int_\tau^\infty a_ja_k\,dt\to0`$. For $`i=l`$ the rest is at most $`C\int_\tau^\infty(t-\tau_1)a_ja_k(t)\,dt`$. This is the tail of a convergent integral, because by Lemma 7.1 (used twice)

```math
\int_{\tau_1}^\infty(t-\tau_1)\,a_ja_k(t)\,dt=\int_{\tau_1}^\infty ds\int_s^\infty a_ja_k(t)\,dt\le C\int_{\tau_1}^\infty a_ja_k\Lambda^{-1}ds\lt \infty .
```

For $`i\ne l`$ let $`o`$ be the third index. Then $`|\dot x_i|\le a_la_o`$, and $`a_la_o(t)=a_la_o(s)\exp(-\int_s^tV_i)`$ for $`s\le t`$. So for all $`s\le t`$

```math
\frac{a_i(s)}{a_l(s)}\,a_la_o(t)=a_ia_o(s)\,e^{-\int_s^tV_i}.
```

The integral of this over $`\{\tau_1\le s\le t,\ t\ge\tau\}`$ is at most $`\int_{\tau_1}^\infty ds\,a_ia_o(s)\int_{\max(s,\tau)}^\infty e^{-\int_s^tV_i}dt`$. By Lemma 7.1 with $`f(t)=e^{-\int_s^tV_i}`$ the inner integral is at most $`C\Lambda(s)^{-1}`$, and for fixed $`s`$ it tends to $`0`$ as $`\tau\to\infty`$. As $`\int a_ia_o\Lambda^{-1}ds\lt \infty`$, dominated convergence shows that the integral tends to $`0`$ as $`\tau\to\infty`$.
All bounds are uniform for curves in $`B'`$. So $`\psi`$ converges, with a uniform bound for its later change that tends to $`0`$. The bound in terms of the starting time and the convergence together give (a). For the claim on ideal points: if $`P\ne P'`$ in $`\mathbb R^3`$, take disjoint balls around them. For late $`\tau`$ the futures of $`(\tau,P)`$ and $`(\tau,P')`$ stay in these balls.

(b) The proper length is at most $`\int N'd\tau\le C\int a_1a_2a_3d\tau\lt \infty`$, with $`C`$ a bound of $`\sqrt{\lambda^2+\omega^2}`$ on the compact region that contains the curve.

(c) Let $`x\in G`$. Some $`\nu_i(x)\ne0`$, and by Section 2 the set of $`n`$ with $`\beta_n=i`$ is infinite. For these $`n`$ choose $`s_n\in(T_n,t_n)`$ with $`\int_{T_n}^{s_n}\Lambda\to\infty`$ so slowly that still $`y_l/y_i\to0`$ at $`s_n`$ for $`l\ne i`$. This is possible, since these ratios tend to $`0`$ at $`T_n`$ and change by at most $`e^{C\int\Lambda}`$. Then $`y_{\max}/\Lambda=y_i/\Lambda\to0`$ and $`n\to\pm e_i`$. If $`\mathsf c_n(x)\ne0`$ for infinitely many of these $`n`$, then
$`|\rho|\to\infty`$ along them and the limit in Lemma 6.1 is the Kasner metric with exponents $`p^{(n)}`$ (constant along a subsequence). Otherwise $`\mathsf c_n(x)=0`$ along a subsequence. Then $`|\omega|\le Cy_i^2/\Lambda`$ by (3.1) and $`\lambda\ge\nu_i^2y_i`$, so $`\rho\to0`$, and the limit is the image of a Kasner metric with respect to the coordinate field of the axis $`i`$, with $`\omega=0`$. This is the Kasner metric with exponents $`p^{(n-1)}`$ up to a constant factor, by the computation in Case 2 of Theorem 3.
In both cases the limit is not flat, since no exponent is $`0`$, and for a Kasner metric $`K_1=16u^2(1+u)^2/(1+u+u^2)^3\cdot t^{-4}\gt 0`$. So $`\ell^4K_1\ge c\gt 0`$ at $`(s_n,x)`$, while $`\ell=N'/\Lambda\le C a_1a_2a_3/\Lambda\to0`$. So $`K_1\to\infty`$ along $`s_n`$. $`\square`$

**Conclusion.** The main theorem follows. Item 1 is Theorem 3(a) applied near a point of $`S^\circ`$, where only $`S`$ itself is met. Item 2 is Theorem 3(b) and (c). Item 3 is Theorem 4. Item 4 is Theorem 5. The surface in $`\mathbb R^3=\mathbb R_\psi\times\Sigma`$ is $`\mathbb R_\psi\times(H\backslash S)`$. $`\square`$

## 8. Remarks

1. *Type IX.* For a Bianchi IX seed and the potential (4.2), $`\omega\geq c\Lambda|\nu|^2`$ in every epoch, so there is no zero surface. This is why the sign pattern $`(+,+,-)`$ is used.
2. *Why the recurrence is at a fixed place.* The surface $`S_n`$ depends only on the labelled exponents $`p^{(n)}`$, which are periodic in $`n`$ in the limit. The error of the true solution at the height $`y_{\max}`$ of the walls is quadratic, by (3.1), and the norm $`\lambda`$ is linear. No fine tuning beyond the choice of the seed is needed.
3. *What stays open.* The solution is constructed with one spatial Killing field $`\partial_\psi`$. It is not proved that there is no second one. What is proved is Theorem 4(d) and, by its proof, that at suitable events with arbitrarily large $`\tau`$ the orbits of local isometries have dimension at most two, since $`K_1`$ and $`K_2`$ are constant on them and $`dK_1\wedge dK_2\ne0`$. It is not shown that recurring spikes exist in the class with two commuting spatial Killing fields, or that they are stable or generic. The seed belongs to a set of positive codimension among type VIII solutions.
