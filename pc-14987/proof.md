# Which lower bounds on the singular orbit force an exponential map to be non-ergodic

## 0. Statement

Let $`f(z)=\lambda e^z`$ with $`\lambda\ne 0`$, $`s_n=f^n(0)`$, $`s_0=0`$, and assume $`|s_n|\to\infty`$. Put

```math
a_n=|s_n|,\quad y_n=\log a_n,\quad b_n=y_1+\dots+y_n,\quad b_0=0,\quad \sigma_n=\mathrm{Re}\,s_n,\quad c=\log|\lambda| .
```

Since $`|s_{n+1}|=|\lambda|e^{\sigma_n}`$ we have $`\sigma_n=y_{n+1}-c`$ for $`n\ge 1`$, and $`\sigma_0=0`$. So $`\sigma_n\to+\infty`$. The map $`f`$ is ergodic if every
measurable $`E`$ with $`f^{-1}(E)=E`$ is null or has null complement.

**The functions $`M_j`$.** Let $`L(r)=\log\log r`$. Put $`D_0=[e,\infty)`$, $`D_{j+1}=\{r\gt e: L(r)\in D_j\}`$, and

```math
M_0(r)=r,\qquad M_{j+1}(r)=\exp\big(L(r)\,M_j(L(r))\big)\quad (r\in D_{j+1}).
```

So $`M_1(r)=\exp((\log\log r)^2)`$ and $`M_2(r)=\exp\big(q\,e^{(\log\log q)^2}\big)`$ with $`q=\log\log r`$.

**Height.** $`H:[0,\infty)\to[0,\infty)`$ is the increasing continuous function with $`H(x)=x`$ on $`[0,1]`$ and $`H(e^x)=H(x)+1`$. If $`H(r)\ge 2j+2`$ then $`r\in D_j`$.

**The counting function of $`G`$.** Let $`G`$ be a function for which at least one $`\lambda`$ satisfies $`|s_n|\ge G(n)`$ for all large $`n`$. Put $`g=\log G`$
(and $`g(n)=-\infty`$ if $`G(n)\le 0`$). Because $`a_{n+1}\le|\lambda|e^{a_n}`$, a bound at time $`n+i`$ also gives a bound at time $`n`$. So we put

```math
\hat g(n)=\sup_{i\ge 0}\log^{[i]}g(n+i),\qquad N_G(r)=\sup\{n\ge 0:\ \hat g(j)\le r \text{ for } 1\le j\le n\}\in[0,\infty],
```

where $`\log^{[i]}`$ is the $`i`$-fold logarithm, with value $`-\infty`$ when it is not defined. If $`g`$ is non-decreasing and $`g(n+1)\le e^{g(n)}`$ for all $`n`$, then
$`\hat g=g`$ and $`N_G(r)`$ is just the number of $`n`$ with $`\log G(n)\le r`$.

**Depth.** For $`r\ge e`$ let $`\ell_G(r)`$ be the least $`j\ge0`$ with $`r\in D_j`$ and $`N_G(r)\ge M_j(r)`$, and $`\ell_G(r)=\infty`$ if there is no such $`j`$. By Lemma 1 below, $`M_j`$ decreases in $`j`$. So a small depth means that $`N_G(r)`$ is large, that is, $`G`$ grows slowly.
A finite or infinite sequence $`r_1\lt r_2\lt \dots`$ (with $`r_i\to\infty`$ if it is infinite) is *admissible* if all $`\ell_G(r_i)`$ are finite and

```math
H(r_{i+1})-2\ell_G(r_{i+1})\ge H(r_i)+1\qquad\text{for all }i.
```

So the height intervals $`[H(r_i)-2\ell_G(r_i),H(r_i)]`$ are disjoint.

**Theorem 1 (exact criterion).** Let $`G`$ be a function for which at least one $`\lambda`$ satisfies $`|s_n|\ge G(n)`$ for all large $`n`$. The following are equivalent.

- (i) Every $`f`$ with $`|s_n|\to\infty`$ and $`|s_n|\ge G(n)`$ for all large $`n`$ is not ergodic.
- (ii) $`\sum_i2^{-\ell_G(r_i)}\lt \infty`$ for every infinite admissible sequence $`(r_i)`$.

**Theorem 2 (regular depth).** Let $`d:\mathbb N\to\mathbb N_0`$ be non-decreasing with $`d(k)\le k/4`$.

- (A) If $`\sum_k2^{-d(k)}/(d(k)+1)\lt \infty`$ and $`N_G(r)\le M_{d(\lfloor H(r)\rfloor)}(r)`$ for all large $`r`$, then the bound $`|s_n|\ge G(n)`$ forces $`f`$ to be non-ergodic.
- (B) If $`\sum_k2^{-d(k)}/(d(k)+1)=\infty`$ and $`N_G(r)\ge M_{d(\lfloor H(r)\rfloor)}(r)`$ for all large $`r`$, then it does not.
- (B') If for some fixed $`j`$ we have $`N_G(r)\ge M_j(r)`$ for an unbounded set of $`r`$, then it does not.

**Corollary 3.** Write $`E_3(x)=\exp\exp\exp x`$.

1. The bound $`|s_n|\ge E_3\big(\log n/(\log\log n)^{C}\big)`$ forces non-ergodicity, for every $`C\gt 0`$. In particular $`|s_n|\ge\exp(\exp(n^{\alpha}))`$ does, for every $`\alpha\gt 0`$.
2. The bound $`|s_n|\ge E_3\big(\log n\cdot\exp(-(\log\log\log n)^{1+\varepsilon})\big)`$ does not, for every $`\varepsilon\gt 0`$. In particular
   $`|s_n|\ge E_3((\log n)^{\beta})`$ does not for any $`\beta\lt 1`$, and $`|s_n|\ge\exp(n^\alpha)`$ does not for any $`\alpha`$.
3. The critical depth is $`\log_2H(r)+\log_2\log_2\log_2H(r)`$. If $`\ell_G(r)\ge\log_2H(r)+(1+\varepsilon)\log_2\log_2\log_2H(r)`$ for large $`r`$ and some $`\varepsilon\gt 0`$, then the bound forces non-ergodicity.
   If $`\ell_G(r)\le\log_2H(r)+\log_2\log_2\log_2H(r)`$ for large $`r`$, then it does not.

(In 1, $`(\log\log n)^{-C}=\exp(-C\log\log\log n)`$. So 1 and 2 compare the exponents $`C\tau`$ and $`\tau^{1+\varepsilon}`$ at $`\tau=\log\log\log n`$.)

Sections 1 to 3 contain the tools. Section 4 proves (ii) $`\Rightarrow`$ (i) in Theorem 1. Sections 5 to 8 prove (i) $`\Rightarrow`$ (ii). Section 9 deduces Theorem 2 and Corollary 3.

**Where to start checking.** The exactness of the criterion rests on Lemma 12 (two runs at the same height) and on the paragraph "Gaps between labels" in the proof of Lemma 13. The scales there are iterated exponentials, so these two steps cannot be tested numerically. The checker tests only the counting step (4.8) that follows them.
A critical reader should begin there.

**Asymptotic statements.** All statements are for large $`n`$ or large $`r`$. No explicit threshold is claimed. The onset can be very late (see the remark after the proof of Corollary 3).

**Conventions.** $`C`$ is a positive constant that may change from line to line. It depends only on $`\lambda`$ (and on $`G`$ in Section 4). "Large" means larger than such a
constant. $`\mathrm{TV}`$ is total variation distance of measures (total mass of $`|\mu-\nu|`$). $`D(w,r)`$ is an open disc. For $`X\in\mathbb Z`$ write $`x=|X|`$ when no confusion is possible.

**Standard facts used.** (S1) If $`|s_n|\to\infty`$ then $`J(f)=\mathbb C`$. (S2) Repelling periodic points are dense in $`J(f)`$. (S3) If $`U`$ is open and non-empty and
$`K`$ is compact with $`0\notin K`$, then $`f^n(U)\supset K`$ for all large $`n`$. (S4) Koebe's distortion theorem. (All four are standard. (S1) and (S3) are recalled in Cui and Wang, arXiv:2308.10565.)

## 1. The functions $`M_j`$

**Lemma 1.** On $`D_{j}`$ the function $`M_j`$ is $`C^1`$ and increasing, and $`0\le rM_j'(r)/M_j(r)\le 1`$. Hence $`M_j(\kappa r)\le\kappa M_j(r)`$ for $`\kappa\ge1`$. Also
$`M_{j+1}\le M_j`$ on $`D_{j+1}`$, $`M_j(r)\le r`$, and $`M_j(r)\ge\log r`$ for all $`j\ge 0`$.

*Proof.* $`D_{j+1}\subset D_j`$, by induction, since $`r\ge L(r)`$ and the $`D_j`$ are up-closed. Let $`\epsilon_j(r)=rM_j'(r)/M_j(r)`$. $`\epsilon_0=1`$. With $`q=L(r)`$ we have
$`r\,dq/dr=1/\log r=e^{-q}`$, so $`\epsilon_{j+1}(r)=\big(M_j(q)+qM_j'(q)\big)e^{-q}=(1+\epsilon_j(q))M_j(q)e^{-q}`$. If $`\epsilon_j\in[0,1]`$ and $`M_j(q)\le q`$, this lies in
$`[0,2qe^{-q}]\subset[0,1]`$. Next $`M_1(r)=e^{q^2}\le e^{e^q}=r`$ for $`q\ge e`$. If $`M_j\le M_{j-1}`$ on $`D_j`$, then $`M_{j+1}(r)=e^{qM_j(q)}\le e^{qM_{j-1}(q)}=M_j(r)`$. So the
$`M_j`$ decrease in $`j`$ and are at most $`M_0(r)=r`$. All steps are one simultaneous induction. Finally $`M_j\ge1`$ gives $`M_{j+1}(r)\ge e^{q}=\log r\geq 1`$. $`\square`$

Put $`\psi_j(v)=\log M_j(e^v)`$. Then $`\psi_0(v)=v`$, and since $`L(e^v)=\log v`$,

```math
\psi_1(v)=(\log v)^2,\qquad \psi_{j+1}(v)=\log v\cdot\exp\big(\psi_j(\log\log v)\big),\qquad 0\le\psi_j'\le1,\qquad \psi_{j+1}\le\psi_j,\qquad \psi_j(v)\ge\log v. \tag{1.1}
```

**Lemma 2.** Let $`|s_n|\ge G(n)`$ for all large $`n`$. Then $`\hat g(n)\lt \infty`$ for all $`n`$, and $`y_n\ge\hat g(n)-1`$ for all large $`n`$. For large $`\varrho`$, the number of $`n\ge1`$ with
$`b_{n-1}\lt \varrho`$ is at most $`N_G(e\varrho)+1`$ (when $`N_G(e\varrho)\lt \infty`$).

*Proof.* Let $`n^*`$ be such that $`y_n\ge g(n)`$ and $`e^{y_n-1}\ge 2+2|c|`$ for $`n\ge n^*`$. We show $`y_n\ge\log^{[i]}g(n+i)-1`$ for $`n\ge n^*`$, by induction on $`i`$. For $`i=0`$ it is the
hypothesis. Let $`i\ge1`$ and $`v=\log^{[i-1]}g(n+i)`$. We may assume $`v\gt 0`$. By induction $`y_{n+1}\ge v-1`$. Now $`y_{n+1}=c+\sigma_n\le |c|+e^{y_n}`$, so $`e^{y_n}\ge v-1-|c|`$. If
$`v\ge 2+2|c|`$, then $`e^{y_n}\ge v/2`$ and $`y_n\ge\log v-1`$. If $`v\lt 2+2|c|`$, then $`y_n\geq\log v`$ by the choice of $`n^*`$. So $`\hat g(n)\le y_n+1\lt \infty`$ for $`n\ge n^*`$, and for smaller
$`n`$ use that $`\hat g(n)`$ is at most the maximum of $`g(n)`$ and $`\log\hat g(n+1)`$ (or $`0`$).
Since all $`\hat g(j)`$ are finite, $`N_G(r)\to\infty`$. Let $`\varrho`$ be large and $`j=N_G(e\varrho)+1`$. Then $`\hat g(j)\gt e\varrho`$ and $`j\ge n^*`$, so $`y_j\gt e\varrho-1\gt \varrho`$. For large $`j`$ we
have $`b_{j-1}\ge0`$, so $`b_j\gt \varrho`$, and $`b_n`$ is increasing for large $`n`$. So $`b_{n-1}\lt \varrho`$ implies $`n-1\lt j`$. $`\square`$

## 2. Boxes, annuli and one step of the dynamics

For $`X,k\in\mathbb Z`$ let $`Q_{X,k}=\{X\le\mathrm{Re}\,w\lt X+1,\ 2\pi k\le\mathrm{Im}\,w\lt 2\pi(k+1)\}`$. For $`m\ge0`$ and $`u\in\mathbb R`$ let $`\mu_{m,u}`$ be the law of

```math
w=s_m+e^{u+t+i\varphi},\qquad t\in[0,1],\ \varphi\in[0,2\pi)\ \text{independent and uniform.}
```

The pair $`(m,u)`$ is called a *state*. Let $`h_0`$ be the density of $`e^{t}\cos\varphi`$. The density of $`\mathrm{Re}\,w`$ under $`\mu_{m,u}`$ is $`e^{-u}h_0(e^{-u}(\cdot-\sigma_m))`$.

**Lemma 3.** $`h_0`$ is even and supported in $`[-e,e]`$. For $`0\lt s\le1`$, $`h_0(s)=(\arcsin s-\arcsin(s/e))/(\pi s)`$. For $`1\le s\le e`$, $`h_0(s)=\arccos(s/e)/(\pi s)`$. It increases on $`(0,1]`$ and
decreases on $`[1,e]`$. So $`\sup h_0=\arccos(1/e)/\pi\lt 0.4`$ and its total variation is less than $`1.6`$.

*Proof.* $`h_0(s)=\int_0^1\pi^{-1}(e^{2t}-s^2)_+^{-1/2}dt`$ and $`\frac{d}{dt}\arccos(se^{-t})=s(e^{2t}-s^2)^{-1/2}`$. This gives the formulas. The power series of $`\arcsin s-\arcsin (s/e)`$ is
odd with coefficients $`\alpha_k(1-e^{-2k-1})\geq 0`$, so $`h_0`$ increases on $`(0,1]`$. On $`[1,e]`$ it is a product of two decreasing non-negative functions. The variation is at most $`4\sup h_0`$. $`\square`$

**Lemma 4 (boxes).** $`\mathrm{TV}\big(\mu_{m,u},\ \sum_{Q}\mu_{m,u}(Q)\,\mathrm{unif}_Q\big)\le Ce^{-u}`$ for $`u\ge0`$, with an absolute constant.

*Proof.* The area density of $`\mu_{m,u}`$ is $`(2\pi|w-s_m|^2)^{-1}`$ on the annulus $`e^u\le|w-s_m|\lt e^{u+1}`$. A box has diameter less than $`7`$. On a box inside the annulus the density has relative
variation at most $`Ce^{-u}`$. Boxes that meet the boundary lie within $`7`$ of two circles of length at most $`2\pi e^{u+1}`$. Their total mass is at most $`Ce^{u}\cdot e^{-2u}`$. $`\square`$

**Lemma 5 (inverse branches).** There is $`c_0\in(0,1/4)`$ such that for $`j\ge0`$, $`i\ge1`$ there is a univalent $`g_{j,i}:D(s_{j+i},c_0a_{j+i})\to\mathbb C`$ with $`f^i\circ g_{j,i}=\mathrm{id}`$ and
$`g_{j,i}(s_{j+i})=s_j`$. It is the composition of the branches $`w\mapsto s_{l-1}+\mathrm{Log}(w/s_l)`$, $`l=j+i,\dots,j+1`$.

*Proof.* For $`r\le a_l/2`$ the branch maps $`D(s_l,r)`$ into $`D(s_{l-1},2r/a_l)`$. Choose $`l_0`$ with $`a_l\ge2`$ for $`l\ge l_0`$. Choose radii $`r_0=1`$, $`r_l=\min(a_l/2,a_lr_{l-1}/2)`$ for
$`1\le l\le l_0`$. Then the branch maps $`D(s_l,r_l)`$ into $`D(s_{l-1},r_{l-1})`$. Let $`c_0\lt 1/4`$ satisfy $`c_0a_l\le r_l`$ for $`1\le l\le l_0`$ and $`2c_0\le r_{l_0}`$. For $`l\gt l_0`$ the
branch maps $`D(s_l,c_0a_l)`$ into $`D(s_{l-1},2c_0)`$, which lies in $`D(s_{l-1},c_0a_{l-1})`$, and in $`D(s_{l_0},r_{l_0})`$ if $`l-1=l_0`$. Compose. $`\square`$

**Turns.** Fix $`n_1`$ such that for $`n\ge n_1`$: $`y_n\ge1`$, $`\sigma_n\ge0`$, $`b_{n-1}\ge0`$, $`b_n`$ is increasing in $`n\ge n_1`$, and $`b_{n-1}\ge y_j`$ whenever $`n_1\le j\lt n`$. (The last property holds for large
$`n_1`$ because $`b_{n-1}-y_j\ge b_{j-1}\ge 0`$.) Let $`x`$ be large. Let $`n(x)`$ be the least $`n`$ with $`b_n\ge x`$. Then $`n(x)\ge n_1`$ and $`b_{n(x)-1}\lt x\le b_{n(x)}`$. Let $`M_*`$ be a large constant, larger than $`2+\sup_n(-\sigma_n)`$.
For $`X\in\mathbb Z`$ with $`|X|\ge M_*`$ define the *next state*

```math
\mathcal S(X)=(0,\,X+c)\ \text{ if }X\gt 0\ \ (\text{right turn}, R),\qquad \mathcal S(X)=(n,\ b_n-x+c),\ n=n(x),\ \text{ if }X=-x\lt 0\ \ (\text{left turn},L).
```

Write $`u(X)`$ for its second entry. The *next station* of a point $`w`$ with $`\lfloor\mathrm{Re}\,w\rfloor=X`$ is $`f(w)`$ for a right turn and $`f^{n+1}(w)`$ for a left turn.

**Lemma 6 (landing law).** Let $`w`$ be uniform on $`Q_{X,k}`$, $`|X|\ge M_*`$. For $`X\gt 0`$ the law of the next station is exactly $`\mu_{0,X+c}`$. For $`X=-x\lt 0`$ and $`\tau=x-b_{n-1}\geq\tau_0`$ ($`\tau_0`$ a constant, $`n=n(x)`$), its
law is within $`Ce^{-\tau}`$ of $`\mu_{n,b_n-x+c}`$ in total variation, and $`|f^{i+1}(w)-s_i|\le Ce^{-\tau}`$ for $`0\le i\lt n`$ and every $`w\in Q_{X,k}`$. The same holds with any $`n\geq 1`$ in place of $`n(x)`$ if
$`\tau=x-b_{n-1}\ge\tau_0`$.

*Proof.* $`\log f(w)=\log\lambda+w`$ modulo $`2\pi i`$. So $`\zeta=f(w)`$ has $`\log|\zeta|`$ uniform on $`c+X+[0,1]`$ and an independent uniform argument. This is the first claim. Let $`X=-x`$. The set $`g_{0,n}(D(s_n,c_0a_n))`$
contains $`D(0,\rho_n)`$ with $`\rho_n=\frac14c_0a_n/|(f^n)'(0)|`$, by Koebe. Since $`f'=f`$, $`|(f^n)'(0)|=a_1\cdots a_n=e^{b_n}`$, so $`\rho_n=\frac14c_0e^{-b_{n-1}}`$ and $`|\zeta|/\rho_n\le Ce^{-\tau}`$. The map $`f^n`$ is univalent on
$`D(0,\rho_n)`$. By Koebe, $`F(\zeta)=(f^n(\zeta)-s_n)/((f^n)'(0)\zeta)`$ satisfies $`|\log F|+|\zeta F'/F|\le C|\zeta|/\rho_n\leq Ce^{-\tau}`$ for $`|\zeta|\le\rho_n/2`$. So in the
coordinates $`\log\zeta`$ and $`\log(f^n(\zeta)-s_n)`$, both modulo $`2\pi i`$, the map $`f^n`$ is a translation plus a function that is $`Ce^{-\tau}`$ small with its derivative. It is injective. The image of the uniform law on
$`[c-x,c-x+1]\times[0,2\pi)`$ has density $`1+O(e^{-\tau})`$ on a set that differs from the translated rectangle by area $`O(e^{-\tau})`$. This is the second claim. For the last claim, $`|f^n(\zeta)-s_n|\le Ca_ne^{-\tau}`$. Pull back by the
branches of Lemma 5. The first pull-back divides by at least $`a_n/2`$, and each further one multiplies by at most $`2/a_l`$, which exceeds $`1`$ only finitely often. $`\square`$

**The chain.** Let $`(X_k)`$ be the Markov chain on integers with $`X_{k+1}=\lfloor\mathrm{Re}\,w\rfloor`$, $`w\sim\mu_{\mathcal S(X_k)}`$. It is stopped when $`|X_k|\lt M_*`$. By Lemmas 4 and 6 it describes the true orbit with an error $`C(e^{-u}+e^{-\tau})`$ per step. In
detail, if the law of a point is within $`\epsilon`$ of $`\mu_{m,u}`$, then with probability at least $`1-\epsilon-Ce^{-u}`$ it can be coupled with a uniform point of a random box with the correct box law.

By Lemma 3, for every Borel set $`B\subset\mathbb R`$ and state $`(m,u)`$,

```math
\mu_{m,u}(\mathrm{Re}\,w\in B)\le0.4\,e^{-u}|B|. \tag{2.1}
```

## 3. Density points

**Lemma 7.** Let $`f^m(z)\notin P(f)=\{s_0,s_1,\dots\}`$ for all $`m`$. There is $`\delta_1\gt 0`$, depending only on $`f`$, such that for infinitely many $`m`$ the branch of $`f^{-m}`$ with $`f^m(z)\mapsto z`$ exists and is univalent on
$`D(f^m(z),\delta_1)`$, and along these $`m`$ the images of $`D(f^m(z),\delta_1/2)`$ shrink to $`z`$.

*Proof.* (The argument follows Lemma 3.2 of Hexagon 2612.06509v1.) By Koebe there is $`C_K\geq 1`$ such that every univalent $`g`$ on $`D(s,\varrho)`$ satisfies $`|g'(w)|\le C_K|g(w_1)-g(s)|/|w_1-s|`$ for $`w,w_1\in D(s,\varrho/4)`$, $`w_1\ne s`$. Let $`r_1=c_0/16`$ and
$`\delta_0=r_1/(12C_K)`$.

Case 1. $`\mathrm{dist}(f^m(z),P(f))\ge2\delta_0`$ for infinitely many $`m`$. The branch is univalent on $`D(f^m(z),2\delta_0)`$, because the finite singular values of $`f^m`$ are $`s_0,\dots,s_{m-1}`$. If the images of $`D(f^m(z),\delta_0)`$ did not shrink,
bounded distortion would give a fixed disc $`D(z,\eta)`$ contained in infinitely many of them. Then $`|(f^m)'|\le 4\delta_0/\eta`$ on $`D(z,\eta/2)`$ for infinitely many $`m`$, by Cauchy's estimate. By (S1) and (S2) that disc contains a repelling periodic
point, where $`|(f^m)'|\to\infty`$. This is a contradiction.

Case 2. $`\mathrm{dist}(f^m(z),P(f))\lt 2\delta_0`$ for all $`m\ge m_0`$. Let $`w_0=f^{m_0}(z)`$ and $`|w_0-s_j|\lt 2\delta_0`$. As long as $`\eta_i=|f^i(w_0)-s_{j+i}|\lt r_1`$, we have $`f^{i+1}(w_0)-s_{j+i+1}=s_{j+i+1}(e^{h}-1)`$ with $`|h|=\eta_i\lt 1/4`$, so
$`\frac12a_{j+i+1}\eta_i\le\eta_{i+1}\le2a_{j+i+1}\eta_i`$. Since $`\eta_0\gt 0`$ and $`a_l\to\infty`$ there is a first $`i\ge1`$ with $`\eta_i\ge r_1`$. (Note $`2\delta_0\lt r_1`$.) Put $`w_1=f^i(w_0)`$. Then $`r_1\le|w_1-s_{j+i}|\le2r_1a_{j+i}\leq\frac18c_0a_{j+i}`$. Let $`g=g_{j,i}`$. Since $`\eta_l\lt r_1\lt \pi`$ for
$`l\lt i`$, the principal logarithms in Lemma 5 return the orbit, so $`g(w_1)=w_0`$. There is $`k`$ with $`|w_1-s_k|\lt 2\delta_0`$. Now $`D(s_k,4\delta_0)\subset D(w_1,6\delta_0)`$ and
$`6\delta_0\leq r_1/2\le\frac12|w_1-s_{j+i}|`$, so this disc lies in $`D(s_{j+i},\frac14c_0a_{j+i})`$. By the choice of $`C_K`$, $`g(D(s_k,4\delta_0))\subset D\big(w_0,6\delta_0C_K|w_0-s_j|/r_1\big)= D(w_0,\frac12|w_0-s_j|)\subset D(s_j,3\delta_0)`$.
Repeat from $`w_1`$ with $`s_k`$ in place of $`s_j`$, and so on. This gives points $`w_l=f^{m_l}(z)`$ with $`m_l`$ strictly increasing, indices $`j_l`$ with $`|w_l-s_{j_l}|\lt 2\delta_0`$, and univalent branches $`D(s_{j_{l+1}},4\delta_0)\to D(s_{j_l},3\delta_0)`$ that send
$`w_{l+1}`$ to $`w_l`$. By the Schwarz lemma they contract the hyperbolic metrics of the discs $`D(s_{j_l},4\delta_0)`$ by a fixed factor less than $`1`$. The disc $`D(w_l,\delta_0)`$ lies in $`D(s_{j_l},3\delta_0)`$ and has bounded hyperbolic diameter in $`D(s_{j_l},4\delta_0)`$. So its image under the
composition shrinks to $`w_0`$. Compose with the local inverse of $`f^{m_0}`$ at $`z`$. Take $`\delta_1=\delta_0`$. $`\square`$

For an invariant set $`E`$ ($`f^{-1}(E)=E`$) we have $`E+2\pi i=E`$. So $`q_E(X)=|E\cap Q_{X,k}|/(2\pi)`$ does not depend on $`k`$.

**Lemma 8.** Let $`E`$ be invariant with $`|E|\gt 0`$ and $`|\mathbb C\setminus E|\gt 0`$. Let $`\mathcal N\subset\mathbb Z`$ be such that $`\mu_{m,u}(\lfloor\mathrm{Re}\,w\rfloor\in\mathcal N)\to0`$ as $`u\to\infty`$, uniformly in those $`m`$ with $`\sigma_m\le e^{u+3}`$.
Then for every $`\varepsilon\gt 0`$ and $`U`$ there is $`X\notin\mathcal N`$ with $`|X|\ge U`$ and $`q_E(X)\ge1-\varepsilon`$.

*Proof.* Let $`z\in E`$ be a density point of $`E`$ that satisfies the hypothesis of Lemma 7. (The excluded set is countable.) By invariance and bounded distortion, there are $`m_l\to\infty`$ and $`w_l=f^{m_l}(z)`$ such that
$`E`$ has density tending to $`1`$ in $`D_l=D(w_l,\delta)`$, $`\delta=\min(\delta_1/2,\frac18)`$. Pass to subsequences.

(a) $`\mathrm{Re}\,w_l`$ bounded. Translate by multiples of $`2\pi i`$ and pass to a limit $`w_*`$. Then $`E`$ contains almost all of $`D(w_*,\delta/2)`$. Since $`f(E)\subset E`$ and $`f`$ maps null sets to null sets, (S3) shows that $`E`$ has full measure.
This is excluded.

(b) $`\mathrm{Re}\,w_l\to+\infty`$. We allow here any fixed $`\delta\in(0,\frac18]`$ and any centres $`w_l`$ with $`\mathrm{Re}\,w_l\to+\infty`$, as long as $`E`$ has density tending to $`1`$ in $`D(w_l,\delta)`$. Let $`R=|\lambda|e^{\mathrm{Re}\,w_l}`$. In the coordinate $`\log\zeta`$ the image $`f(D_l)`$ is a disc of radius $`\delta`$, on which $`f`$ is injective. So the image of the uniform law on $`D_l`$ has area density
$`(\pi\delta^2|\zeta|^2)^{-1}`$ on $`f(D_l)`$, a region in $`\{e^{-\delta}R\le|\zeta|\le e^{\delta}R\}`$ with boundary length at most $`C_\delta R`$. As in Lemma 4 it is within $`C_\delta/R`$ of a mixture $`\sum p_Q\mathrm{unif}_Q`$. It is also bounded by $`C_\delta\sum_{|j|\le1}\mu_{0,\log R+j}`$. So the
boxes with $`\lfloor\mathrm{Re}\rfloor\in\mathcal N`$ or $`|\mathrm{Re}|\le R^{1/2}`$ have mass tending to $`0`$. Since $`\sum p_Q\,|E\cap Q|/|Q|\to1`$, some $`Q_{X,k}`$ with $`X\notin\mathcal N`$, $`|X|\ge R^{1/2}-1`$ has $`q_E(X)\ge1-\varepsilon`$.

(c) $`\mathrm{Re}\,w_l=-x_l\to-\infty`$. Let $`n=n(x_l)`$, so $`n\to\infty`$, and let $`\tau=x_l-b_{n-1}\gt 0`$ and $`v=b_n-x_l+c\ge c`$. Let $`T\geq\tau_0+1`$ be a constant so large that the errors in the proof of Lemma 6 are less than $`1/10`$ for $`\tau\ge T-1`$.

(c1) $`\tau\ge T`$ for infinitely many $`l`$. By the proof of Lemma 6, $`f^{n+1}`$ is injective on $`D_l`$, and in the coordinates $`w`$ and $`\log(\cdot-s_n)`$ it is a translation plus a function that is small in $`C^1`$. By Koebe it has bounded distortion on $`D_l`$ (reduce $`\delta`$ by a factor $`2`$ if necessary).
So $`V_l=f^{n+1}(D_l)`$ has diameter and inner radius comparable to $`\delta e^{v}`$, it lies in $`\{e^{v-1}\le|w-s_n|\le e^{v+1}\}`$, and $`E`$ has density tending to $`1`$ in $`V_l`$.
Suppose first that $`\sigma_n\gt e^{v+2}`$ for infinitely many $`l`$. Since $`v\ge c`$, at least half of the area of $`V_l`$ is covered by disjoint discs of one constant radius $`\delta'\le\frac18`$ that are contained in $`V_l`$. In one of them $`E`$ has density tending to $`1`$. On this disc $`\mathrm{Re}\ge\sigma_n-e^{v+1}\ge\sigma_n/2\to\infty`$.
So (b) applies to these discs. Suppose now that $`\sigma_n\le e^{v+2}`$ for all large $`l`$. Then $`v\to\infty`$. The image of the uniform law on $`D_l`$ has an area density on $`V_l`$ whose logarithm has gradient at most $`C_\delta e^{-v}`$, and $`\partial V_l`$ has length at most $`C_\delta e^{v}`$. So it is within $`C_\delta e^{-v}`$ of a mixture of
uniform laws on boxes, and it is bounded by $`C_\delta\sum_{|j|\le1}\mu_{n,v+j}`$. (For $`|j|\le1`$ we have $`\sigma_n\le e^{(v+j)+3}`$.) The end of the argument in (b) applies, with $`e^v`$ in place of $`R`$.

(c2) $`\tau\lt T`$ for all large $`l`$. Use the index $`n-1`$. Here $`x_l-b_{n-2}=\tau+y_{n-1}\to\infty`$. By Lemma 6 and its proof with $`n-1`$ in place of $`n`$, $`f^{n}`$ maps $`D_l`$ with bounded distortion onto a region in
$`\{\frac12e^{c-T-1}\le|w-s_{n-1}|\le2e^{c+1}\}`$ that contains a disc of a fixed radius $`\delta'=\delta'(\delta,T)\le\frac18`$ in which $`E`$ has density tending to $`1`$. On it $`\mathrm{Re}\ge\sigma_{n-1}-2e^{c+1}\to\infty`$. Again (b) applies. $`\square`$

## 4. Theorem 1, (ii) implies (i)

Let $`G`$ satisfy (ii), and let $`f`$ be a map with $`|s_n|\to\infty`$ and $`|s_n|\ge G(n)`$ for all large $`n`$.

**The depth tends to infinity.** If $`\ell_G(r)\le j`$ for a fixed $`j`$ and an unbounded set of $`r`$, then a sparse sequence of such $`r`$ is admissible and has an infinite sum. This contradicts (ii). So $`\ell_G(r)\to\infty`$ as $`r\to\infty`$.

For large $`u`$ put

```math
N(u)=\#\{n\ge1:b_{n-1}\lt e^{u+2}\},\qquad \nu(u)=\log(N(u)+1),\qquad \Delta(u)=\ell_G(e^{u+3})\in[0,\infty].
```

By Lemma 2, $`N(u)+1\le N_G(e^{u+3})+2`$. If $`j\lt \Delta(u)`$ and $`e^{u+3}\in D_j`$, then $`N_G(e^{u+3})\lt M_j(e^{u+3})\le e^3M_j(e^u)`$ by the definition of $`\ell_G`$ and Lemma 1. (If $`e^u\in D_j`$.) So

```math
\nu(u)\le\psi_j(u)+4\ \text{ for every } j\lt \Delta(u)\text{ with }e^u\in D_j,\qquad\text{and}\qquad\Delta(u)\ge8 \text{ for large }u. \tag{4.1}
```

### 4.1 Good steps

**The set $`S`$.** Let $`S=\{0\}\cup\{y_n: n\ge n_1,\ y_n\ge2b_{n-1}\}`$. We take $`n_1`$ so large that $`b_{n-1}\ge4`$ for $`n\ge n_1`$. If $`y_n,y_{n'}\in S`$ with $`n\lt n'`$ then $`y_{n'}\ge2b_{n'-1}\ge2y_n`$. So the non-zero points of $`S`$ at least double from one to the next, and $`S\cap[0,t]`$ has at most
$`2+\log_2t`$ points for $`t\ge1`$. If $`n\ge n_1`$ and $`y_n\notin S`$ then $`y_n\lt 2b_{n-1}`$. For $`y_n\in S\setminus\{0\}`$ put

```math
\zeta_n=\min\big(\sqrt{y_n},\ e^{\sqrt{b_{n-1}}}/b_{n-1}\big),\qquad Z_n=[y_n,y_n+\zeta_n),\qquad Z_n^-=[y_n,y_n+\tfrac12\zeta_n).
```

**Definition.** Let $`u_*`$ be large. A state $`(m,u)`$ is *valid* if $`u\ge u_*`$ and either $`m=0`$ or $`m\ge n_1`$, $`b_m\le u^2`$. Let $`(m,u)`$ be valid, let $`w`$ be a point, $`X=\lfloor\mathrm{Re}\,w\rfloor`$ and $`(m',u')=\mathcal S(X)`$. The step is *good* if

- (g1) $`|X|\ge e^u/u^2`$, and $`x\le e^{u+1}+1`$ if $`X\lt 0`$, and $`|X-\sigma_m|\leq e^{u+1}+1`$ if $`X\gt 0`$,
- (g2) if $`X\lt 0`$ then $`x-b_{n(x)-1}\ge u`$,
- (g3) $`u'\gt 0`$ and $`\mathrm{dist}(u',S)\ge e^u/K`$, where $`K=K_R(u)=u^2`$ if $`X\gt 0`$ and $`K=K_L(u)=(N(u)+1)u^2`$ if $`X\lt 0`$.

By (4.1) with $`j=1`$, $`\log K_L(u)\le\psi_1(u)+2\log u+4\leq 2(\log u)^2`$. So $`e^u/K\ge e^{0.99u}`$ for large $`u`$. The upper bounds in (g1) are automatic under $`\mu_{m,u}`$, because $`\sigma_m\ge0`$.

**Lemma 9.** Let $`(m,u)`$ be valid and $`w\sim\mu_{m,u}`$. The step is good with probability at least $`1-C/u`$. The probability of a left turn is at most $`\frac12`$. After a good step $`(m',u')`$ is valid and $`u'\ge e^{0.99u}`$. There is a constant $`C_1\geq 1`$ with

```math
\mathrm{dist}(u',S)\le C_1e^u,\qquad \log u'\le C_1e^u ,\tag{4.2}
```

and after a good right turn even $`\log u'\le 2u^2`$. After a good left turn that lands at $`s_n`$, $`u'\lt y_n`$ and $`\log u'\le y_{n-1}+C_1`$. After every good step $`u'\notin\bigcup_nZ_n`$.

*Proof.* We use (2.1). *Left turns have probability at most $`\frac12`$*, because $`\sigma_m\ge0`$ and $`h_0`$ is even.

*(g1)* fails with probability at most $`e^{-u}(2e^u/u^2+2)`$. *(g2)* For a left turn $`x\le e^{u+1}+1`$, so $`n(x)`$ is one of at most $`N(u)`$ indices. So (g2) fails with probability at most $`e^{-u}N(u)(u+1)\le Ce^{-u/2}`$.

*(g3), right turns.* Here $`u'=X+c`$ and $`|X-\sigma_m|\le e^{u+1}+1`$. If $`\sigma_m\le10e^{u+2}`$, then only points of $`S`$ below $`Ce^u`$ matter. There are at most $`2u+C`$ of them. If $`\sigma_m\gt 10e^{u+2}`$, then the relevant points of $`S`$ lie in an interval of length less than $`4e^{u+1}`$ to the right of $`8e^{u+2}`$. By the
doubling property there is at most one. So (g3) fails with probability at most $`e^{-u}(2u+C)(2e^{u}/u^2+2)\le C/u`$.

*(g3), left turns.* Here $`u'=b_n-x+c`$ with $`n=n(x)`$. For each index $`n`$ with $`b_n\le10e^{u+2}`$ we have $`u'\le b_n+c`$, so at most $`2u+C`$ points of $`S`$ matter. For each of them the bad set of $`\mathrm{Re}\,w`$ has length at most $`2e^u/K_L+2`$. There are at most $`N(u)`$ such $`n`$, so the total probability is at most
$`e^{-u}N(u)(2u+C)(2e^u/K_L+2)\le C/u`$. Since $`x\le e^{u+1}+1`$, at most one further index $`n`$ occurs, namely the first with $`b_n\gt 10e^{u+2}`$. For it $`u'\in[b_n-e^{u+1}-C,\,b_n+C]`$. The points of $`S`$ within $`e^u`$ of this interval exceed $`8e^{u+2}`$ and lie in an interval of length less than
$`4e^{u+1}`$. So there is at most one, and the bad probability is at most $`C/K_L`$.

*Validity.* Since $`0\in S`$, $`u'\ge\mathrm{dist}(u',S)\ge e^u/K\ge e^{0.99u}`$. After a left turn $`m'=n\ge n_1`$ and $`b_n=x+u'-c\le e^{u+1}+1+u'+|c|\le u'^2`$.

*(4.2), left turns.* $`b_{n-1}\lt x\le e^{u+1}+1`$, and by (g2) $`u'=y_n-(x-b_{n-1})+c\le y_n-u+c\lt y_n`$. If $`y_n\in S`$, then $`|u'-y_n|\le x+|c|\le C e^u`$. If $`y_n\notin S`$, then $`u'\lt y_n\le2b_{n-1}\le Ce^u`$ and $`0\in S`$. Next, $`y_n\le|c|+e^{y_{n-1}}`$, so
$`\log u'\le y_{n-1}+C`$, and $`y_{n-1}\le b_{n-1}\le Ce^u`$.

*(4.2), right turns.* If $`m=0`$, then $`u'\le e^{u+1}+C`$. Let $`m\ge n_1`$. Then $`\sigma_m=y_{m+1}-c`$. If $`y_{m+1}\in S`$, then $`|u'-y_{m+1}|\le e^{u+1}+1`$. If not, then $`u'\le y_{m+1}+e^{u+1}+C\leq2b_m+e^{u+1}+C\le2u^2+e^{u+1}+C`$. Further $`u'\le a_m+e^{u+1}+C\le e^{b_m}+e^{u+1}+C`$, and $`b_m\le u^2`$. So
$`\log u'\le2u^2\leq e^u`$.

*The sets $`Z_n`$.* Suppose $`u'\in Z_n`$, $`y_n\in S\setminus\{0\}`$. Then $`\mathrm{dist}(u',S)\lt \zeta_n\le\sqrt{y_n}`$. As $`u'\ge e^{0.99u}`$ is large, $`y_n`$ is large. *Left turn, landing at $`s_{n'}`$.* As $`u'\lt y_{n'}`$, $`n'\ne n`$. If $`n'\lt n`$, then $`u'\lt y_{n'}\le b_{n-1}\le y_n/2`$, a contradiction. If $`n'\gt n`$, then
$`y_n\le b_{n'-1}\lt x\le e^{u+1}+1`$, so $`\mathrm{dist}(u',S)\ge e^{0.99u}\ge\sqrt{y_n}`$, a contradiction. *Right turn.* If $`m=0`$, then $`y_n\le u'\le e^{u+1}+C`$, and $`e^u/u^2\ge\sqrt{y_n}`$, a contradiction. Let $`m\ge n_1`$. If $`m+1=n`$, then $`b_{n-1}=b_m\le u^2`$, and since $`v\mapsto e^v/v^2`$ increases for $`v\ge2`$,
$`\mathrm{dist}(u',S)\ge e^u/u^2\ge e^{\sqrt{b_{n-1}}}/b_{n-1}\ge\zeta_n`$, a contradiction. If $`m+1\gt n`$, then $`y_n\le b_m\le u^2`$ and $`e^u/u^2\geq\sqrt{y_n}`$, a contradiction. If $`m+1\lt n`$, then $`y_{m+1}\le y_n/2`$ and $`y_n\le u'\le y_{m+1}+e^{u+1}+C`$. So $`y_n\le2e^{u+1}+C`$, and again $`e^u/u^2\ge\sqrt{y_n}`$, a contradiction. $`\square`$

### 4.2 The decoder

For $`t\ge e`$ put $`\mathrm{dist}^*(t)=0`$ if $`t\in\bigcup_nZ_n^-`$ and $`\mathrm{dist}^*(t)=\mathrm{dist}(t,S)`$ otherwise, and

```math
\mathcal D(t)=\log\big(\mathrm{dist}^*(t)+\log t\big)\quad(t\ge e),\qquad\mathcal D(t)=0\quad(t\lt e).
```

Since $`0\in S`$, $`\mathcal D(t)\le\log(2t)\leq t`$ for $`t\ge e`$. So $`\mathcal D^i(t)\le\log(2t)`$ for all $`i\ge1`$ and $`t\geq e`$. ($`\mathcal D^i`$ is the $`i`$-th iterate.)

**Lemma 10 (deterministic).** Let $`C_1\ge1`$, $`K\ge1`$, $`u\ge0`$, $`u'\ge e`$ satisfy $`\log u'\le C_1e^u`$, $`e^u/K\le\mathrm{dist}(u',S)\le C_1e^u`$ and $`u'\notin\bigcup Z_n`$. Let $`|\hat u'-u'|\le E'\le u'/2`$ and $`\hat u'\ge e`$. Then

```math
|\mathcal D(\hat u')-u|\le\log(8C_1K)+\log^+\frac{E'}{\log u'} .
```

If moreover $`E'\le e^u/(2K)`$, then $`|\mathcal D(\hat u')-u|\le\log(8C_1K)`$.

*Proof.* We have $`\hat u'\in[u'/2,3u'/2]`$, so $`0.3\log u'\le\log\hat u'\le2\log u'`$ (use $`u'\ge e`$). *Upper bound.* $`\mathrm{dist}^*\le\mathrm{dist}`$, so the argument of the logarithm in $`\mathcal D(\hat u')`$ is at most $`C_1e^u+E'+2C_1e^u`$. If $`E'\le C_1e^u`$, this is at most $`4C_1e^u`$. Otherwise $`E'\gt C_1e^u\ge\log u'`$, and it is at most
$`4E'=4\frac{E'}{\log u'}\log u'\le4C_1e^u\frac{E'}{\log u'}`$.
*Lower bound.* Let $`E'\le e^u/(2K)`$. Then $`E'\le\frac12\mathrm{dist}(u',S)`$. We claim $`\hat u'\notin Z_n^-`$. If $`u'\lt y_n`$, then $`\hat u'\le u'+E'\lt y_n`$. If $`u'\ge y_n`$, then $`u'\ge y_n+\zeta_n`$ and $`\hat u'-y_n\ge(u'-y_n)-\frac12\mathrm{dist}(u',S)\ge\frac12(u'-y_n)\ge\frac12\zeta_n`$. This proves the claim. So $`\mathrm{dist}^*(\hat u')=\mathrm{dist}(\hat u',S)\ge e^u/(2K)`$.
Let $`E'\gt e^u/(2K)`$ and $`F=E'/\log u'`$. If $`F\ge1`$, then $`\log\hat u'\ge0.3E'/F\ge e^u/(8KF)`$. If $`F\lt 1`$, then $`\log\hat u'\ge0.3\log u'\gt 0.3E'\geq e^u/(8K)`$. $`\square`$

**Paths and errors.** A *good path* is a sequence of integers $`X_0,X_1,\dots`$ with states $`(m_0,u_0)=(0,V)`$, $`(m_{k+1},u_{k+1})=\mathcal S(X_k)`$, all of whose steps are good. Here $`V`$ is large. For $`0\le k\le m`$ put

```math
\hat u_k=\mathcal D^{m-k}(u_m),\qquad E_k=E_k^{(m)}=|\hat u_k-u_k|,\qquad\gamma(v)=32(\log v)^2=32\psi_1(v).
```

The path *fails at $`k`$ for the horizon $`m`$* if $`E_k^{(m)}\gt \gamma(u_k)`$. Suppose that this happens for some $`k\leq m`$, and take the largest such $`k`$. Then $`k\lt m`$, and $`E_i\le\gamma(u_i)\le u_i/2`$ for $`k\lt i\le m`$. So Lemma 10 applies to the steps $`i=k,\dots,m-1`$, with $`u=u_i`$, $`u'=u_{i+1}`$, $`E'=E_{i+1}`$.

- *Right turn at $`i`$.* Then $`E_{i+1}\le32(2u_i^2)^2\le e^{u_i}/(2u_i^2)`$, so $`E_i\le\log(8C_1u_i^2)\lt 4\log u_i`$.
- *Left turn at $`i`$.* Then

```math
E_i\le\log(8C_1K_L(u_i))+\log^+(E_{i+1}/\log u_{i+1}), \tag{4.3}
```

and if $`E_i\gt \log(8C_1K_L(u_i))`$, then $`E_{i+1}\gt e^{u_i}/(2K_L(u_i))`$.

**Runs.** From now on we shift the numbering so that the largest failing index is $`0`$, and write $`u_0,u_1,\dots`$ for the levels from there on. Let $`I\ge0`$ be the least $`i`$ with $`\log(8C_1K_L(u_i))\gt \frac14E_i`$. We call $`(u_0,\dots,u_I)`$ the *run* of the failure and $`u_I`$ its *top*.

**Lemma 11.** Let $`V`$ be large. The number $`I`$ exists, $`I\lt m-k`$, and the turns $`0,1,\dots,I`$ are left turns. For $`0\le i\lt I`$, let the turn $`i`$ land at $`s_n`$. Then:

1. $`E_{i+1}\ge e^{u_i}/(2K_L(u_i))`$ and $`E_{i+1}\ge\log u_{i+1}\cdot e^{3E_i/4}`$,
2. $`\log u_{i+1}\ge e^{0.49u_i}`$, and $`|H(u_{i+1})-H(u_i)-2|\le C/\log u_i`$,
3. $`y_n\in S`$, $`y_n/2\le u_{i+1}\lt y_n`$ and $`y_n-u_{i+1}\le C_1e^{u_i}`$,
4. if $`\hat u_i\le u_i`$, then $`u_i-\log\log u_{i+1}\ge E_i-1`$. If $`\hat u_i\gt u_i`$, then $`\hat u_{i+1}\lt u_{i+1}`$.

For $`0\le i\le I`$ we have $`E_i\ge32\psi_{i+1}(u_i)`$. Finally $`I+1\ge\Delta(u_I)\geq 8`$.

*Proof.* We have $`E_0\ge32\psi_1(u_0)`$. Let $`i\ge0`$ be such that no $`i'\lt i`$ satisfies the inequality that defines $`I`$, and assume $`E_i\ge32\psi_{i+1}(u_i)`$. By (1.1) $`E_i\ge32\log u_i`$. So the turn $`i`$ exists ($`E=0`$ at the horizon) and is not a right turn. If the defining inequality holds for $`i`$, then $`I=i`$. Otherwise
$`\log(8C_1K_L(u_i))\le\frac14E_i`$, and (4.3) and the line after it give 1. By $`E_{i+1}\le32(\log u_{i+1})^2`$ and $`e^{u_i}/(2K_L)\ge e^{0.985u_i}`$ we get the first part of 2. With (4.2), $`e^{0.49u_i}\le\log u_{i+1}\le C_1e^{u_i}`$, so $`2+H(0.49u_i)\le H(u_{i+1})\le2+H(u_i+\log C_1)`$. For $`x\ge e`$ we have $`0\le H'(x)\le1/(x\log x)`$. (Indeed
$`H'(x)=H'(\log x)/x`$, and $`H'(y)\le\min(1,1/y)`$ by the same formula.) So the second part of 2 holds. For 3: if $`y_n\notin S`$, then $`u_{i+1}\lt y_n\lt 2b_{n-1}\le Ce^{u_i}`$, which contradicts 2. The rest of 3 is in the proof of (4.2) and in Lemma 9, with 2.

For the induction, (4.2) gives $`\log\log u_{i+1}\le u_i+\log C_1`$. By (1.1), $`\psi_{i+2}(u_{i+1})=\log u_{i+1}\exp(\psi_{i+1}(\log\log u_{i+1}))\le\log u_{i+1}\cdot C_1e^{\psi_{i+1}(u_i)}`$. By 1, $`E_{i+1}\ge\log u_{i+1}\cdot e^{24\psi_{i+1}(u_i)}`$. Since $`\psi_{i+1}(u_i)\ge\log u_i`$ is large,
$`E_{i+1}\ge32\psi_{i+2}(u_{i+1})`$. (All functions are defined, since by 2 $`H(u_i)\ge H(u_0)+2i-1`$. The errors $`C/\log u_i`$ have a small sum because $`u_{i+1}\ge e^{0.99u_i}`$.) As the horizon is finite, $`I`$ exists.

At the top, $`\nu(u_I)+2\log u_I+\log(8C_1)\gt \frac14E_I\ge8\psi_{I+1}(u_I)`$. So $`\nu(u_I)\ge5\psi_{I+1}(u_I)\gt \psi_{I+1}(u_I)+4`$. By (4.1), $`I+1\ge\Delta(u_I)`$.

Proof of 4. Write $`u=u_i`$, $`u'=u_{i+1}`$, $`\hat u'=\hat u_{i+1}`$. If $`\hat u_i\le u`$, then $`u-E_i=\hat u_i\ge\log\log\hat u'\ge\log\log(u'/2)\ge\log\log u'-1`$. Let $`\hat u_i=u+E_i`$. Then $`\mathrm{dist}^*(\hat u')+\log\hat u'=e^{u+E_i}`$, and $`\log\hat u'\le2C_1e^u\le\frac12e^{u+E_i}`$. So $`\mathrm{dist}^*(\hat u')\ge\frac12e^{u+E_i}\gt 0`$. Hence $`\hat u'\notin Z_n^-`$.
By 2 and 3 and $`E_{i+1}\le32(\log u')^2`$, $`|\hat u'-y_n|\le32(\log u')^2+C_1e^{u}\leq C(\log u')^{3}\le y_n/4`$. So $`y_n`$ is the point of $`S`$ closest to $`\hat u'`$. Suppose $`\hat u'\ge y_n`$. Then $`\hat u'\ge y_n+\frac12\zeta_n`$, and since $`u'\lt y_n`$, $`E_{i+1}\ge\frac12\zeta_n`$. But
$`b_{n-1}\ge y_{n-1}\ge\log u'-C_1`$ by Lemma 9, and $`v\mapsto e^{\sqrt v}/v`$ increases for $`v\ge4`$. So $`\zeta_n\ge\min\big(\sqrt{u'},e^{\sqrt{\log u'-C_1}}/\log u'\big)\gt 64(\log u')^2`$, a contradiction. So $`\hat u'\lt y_n`$ and $`\hat u'\le y_n-\frac12e^{u+E_i}`$. By 3, $`u'\ge y_n-C_1e^{u}\gt \hat u'`$. $`\square`$

### 4.3 Two runs at the same height

**Lemma 12.** Let $`V`$ be large. Let $`(u_0,\dots,u_I)`$ and $`(v_0,\dots,v_{I'})`$ be runs of two failures (for possibly different good paths and horizons, both starting at level $`V`$). Let $`0\le a\le I-3`$ and $`|H(u_a)-H(v_0)|\le0.6`$. Then $`I-a+1\ge\Delta(u_I)`$.

*Proof.* Let $`E_i`$ and $`E_i'`$ be the errors of the two runs. By Lemma 11, $`I'\ge7`$, so the steps $`0,1,2`$ of the second run and $`a,a+1,a+2`$ of the first run are before the tops. By Lemma 11, part 2, $`|H(u_{a+i})-H(v_i)|\le0.7`$ for $`i\le3`$.

*Common landing.* Let $`i\le2`$, and let the steps $`a+i`$ and $`i`$ of the two runs land at $`s_n`$ and $`s_{n'}`$, with $`x`$ and $`x'`$ the absolute values of the integers $`X`$ there. We claim $`n=n'`$. If $`n'\gt n`$, then $`e^{v_i+1}+1\ge x'\gt b_{n'-1}\ge y_n\gt u_{a+i+1}\ge\exp(e^{0.49u_{a+i}})`$. So $`v_i\ge e^{0.48u_{a+i}}`$ and
$`H(v_i)\ge1+H(0.48u_{a+i})\ge H(u_{a+i})+0.9`$, a contradiction. The case $`n'\lt n`$ is symmetric.

*Choice of $`i`$.* If $`\hat v_0\le v_0`$ let $`i=0`$. Otherwise let $`i=1`$. Then $`\hat v_1\lt v_1`$ by Lemma 11, part 4. In both cases put $`P=E'_i`$. Then

```math
P\ge32\psi_{i+1}(v_i),\qquad v_i-\log\log v_{i+1}\ge P-1. \tag{4.4}
```

Write $`U=u_{a+i}`$, $`U'=u_{a+i+1}`$, $`U''=u_{a+i+2}`$. Let $`n`$ and $`n_+`$ be the common landing indices of steps $`i`$ and $`i+1`$, let $`x_1`$ and $`x_2`$ be the values of $`|X|`$ in step $`a+i`$ of the first run and in step $`i`$ of the second run. By Lemma 11, part 3, $`U',v_{i+1}\in[y_n/2,y_n]`$, so $`\log v_{i+1}\ge\frac12\log U'`$. By (g1), (4.4) and $`P\ge32\log v_i`$,

```math
x_2\ge v_i^{-2}e^{v_i}\ge e^{-P/16}e^{P-1}\log v_{i+1}\ge e^{3P/4}\log U'. \tag{4.5}
```

Since $`x_2\gt b_{n-1}`$, Lemma 9 gives $`\log\log U'\le\log(b_{n-1}+C_1)\le v_i+2`$. In the same way the integer $`X`$ of the second run in step $`i+1`$ has modulus greater than $`b_{n_+-1}`$, so $`\log\log U''\le v_{i+1}+2`$.
Put $`\kappa(v)=\psi_4(v)+2\log v+5`$. By (4.1) with $`j=4`$, $`2K_L(v)\le e^{\kappa(v)}`$ for large $`v`$. We have $`0\le\psi_4'(v)\le2v^{-1}\log v`$ by the proof of Lemma 1, so $`v-\kappa(v)`$ increases for large $`v`$. Also $`\kappa(v_i)\le4\psi_{2}(v_i)\leq P/8`$, and

```math
\kappa(U')\le2\psi_4(U')+2\log U'+5\le6\log U'\,e^{\psi_3(v_i+2)}\le\log U'\cdot e^{P/16+5} .\tag{4.6}
```

*Claim.* $`E_{a+i+2}\ge\log U''\cdot\exp\big(\tfrac12\log U'\cdot e^{P/2}\big)`$.

Case 1: $`x_1\le x_2/2`$. Since both land at $`s_n`$, $`U'-v_{i+1}=x_2-x_1\ge x_2/2`$. So $`U'-\log\log U''\ge x_2/2-2\geq\log U'\cdot e^{P/2}`$ by (4.5). By Lemma 11, part 1, $`E_{a+i+2}\ge e^{U'-\kappa(U')}=\log U''\cdot e^{U'-\log\log U''-\kappa(U')}`$. With (4.6) the claim follows.

Case 2: $`x_1\gt x_2/2`$. Since $`x_1\le e^{U+1}+1`$, $`U\ge\log x_2-2=:U_0`$. Here $`U_0\le v_i`$. So $`E_{a+i+1}\ge e^{U-\kappa(U)}\ge e^{U_0-\kappa(U_0)}\ge x_2e^{-2-\kappa(v_i)}\ge\log U'\cdot e^{P/2}`$, by (4.5). By Lemma 11, part 1, $`E_{a+i+2}\ge\log U''\cdot e^{3E_{a+i+1}/4}`$. The claim follows.

*Conclusion.* By (1.1), $`\log\log U''\le U'+\log C_1`$ and $`\log\log U'\le v_i+2`$,

```math
\psi_{i+3}(U'')\le\log U''\cdot C_1\exp(\psi_{i+2}(U')),\qquad\psi_{i+2}(U')\le\log U'\cdot\exp(\psi_{i+1}(v_i)+2)\le\log U'\cdot e^{P/32+2}.
```

So the claim gives $`E_{a+i+2}\ge32\psi_{i+3}(U'')`$. That is, $`E_{a+l}\ge32\psi_{l+1}(u_{a+l})`$ for $`l=i+2\le3\le I-a`$. The induction in the proof of Lemma 11 carries this to $`l=I-a`$. As at the end of that proof, $`\nu(u_I)\ge5\psi_{I-a+1}(u_I)\gt \psi_{I-a+1}(u_I)+4`$, and therefore $`I-a+1\ge\Delta(u_I)`$. $`\square`$

### 4.4 Failures are rare

Let $`V`$ be large, $`w_0\sim\mu_{0,V}`$, and let $`w_0,w_1,\dots`$ be the successive stations and $`X_k=\lfloor\mathrm{Re}\,w_k\rfloor`$. Let $`\mathcal G_V`$ be the set of $`w_0`$ for which $`(X_k)`$ is a good path and does not fail at any $`k`$ for any horizon $`m\ge k`$.

**Lemma 13.** $`\mu_{0,V}(\mathcal G_V)\to1`$ as $`V\to\infty`$.

*Proof.* *Comparison with the chain.* While steps are good, $`u_{k}\ge v_k`$ where $`v_0=V`$, $`v_{k+1}=e^{0.99v_k}`$, and by (g2) the errors of Lemmas 4 and 6 are at most $`Ce^{-u_k}`$. So for every $`m`$ the law of the true sequence $`(X_0,\dots,X_m)`$, stopped at the first step that is not good, is within $`C\sum_ke^{-v_k}\le Ce^{-V}`$ of the
same law for the chain. So it suffices to prove the statement for the chain. There the probability of a step that is not good is at most $`C\sum_k1/v_k\le C/V`$. By Lemma 9 and the Markov property, for every $`k`$ and $`l\geq 1`$, given $`X_0,\dots,X_{k-1}`$, the next $`l`$ steps are good left turns with probability at most $`2^{-l}`$. On a good path
$`H(u_{k+1})\ge1+H(0.99u_k)\gt H(u_k)+\frac12`$.

*Classes and labels.* For $`\iota\in\{0,1,2,3\}`$ and an integer $`j`$ let $`\mathcal C_{\iota,j}=[2j+\frac\iota2,2j+\frac\iota2+\frac12)`$. Let $`B_\iota`$ be the set of $`j`$ such that some failure of some good path starting at level $`V`$ has a run with $`H(u_0)\in\mathcal C_{\iota,j}`$. For $`j\in B_\iota`$ choose such a run with the smallest possible $`I`$. Write $`A_j=A_{\iota,j}`$ for this $`I`$ and
$`\delta_j=\Delta(u_I)`$ for its top. A good path has at most one $`k`$ with $`H(u_k)\in\mathcal C_{\iota,j}`$. If it fails, then for some $`\iota`$ and $`j\in B_\iota`$ there is $`k`$ with $`H(u_k)\in\mathcal C_{\iota,j}`$ and the turns $`k,\dots,k+A_j`$ are left turns. So

```math
P(\text{good path with a failure})\le\sum_{\iota}\sum_{j\in B_\iota}2^{-A_j-1}. \tag{4.7}
```

*Gaps between labels.* Fix $`\iota`$. Let $`j,j_2\in B_\iota`$ with $`j\le j_2\leq j+A_j-3`$, and let $`a=j_2-j`$. By Lemma 11, part 2, the chosen run with label $`j`$ has $`|H(u_a)-H(u_0)-2a|\le0.1`$. So $`|H(u_a)-H(v_0)|\le0.6`$ for the run $`(v_i)`$ of a failure with label $`j_2`$. By Lemma 12, $`A_j-a+1\ge\delta_j`$. Hence

```math
B_\iota\cap J_j=\emptyset,\qquad J_j=\{l\in\mathbb Z: j+A_j+1-\delta_j\lt l\le j+A_j-3\}.
```

$`J_j`$ has $`\delta_j-4\ge4`$ elements. Let $`q_j`$ be the number of elements of $`B_\iota`$ in $`(j,j+A_j+1-\delta_j]`$. (By Lemma 11, $`A_j+1\ge\delta_j`$.) Then $`A_j+1\ge\delta_j+q_j`$, so $`2^{-A_j}\le2^{1-q_j-\delta_j}`$.
Let $`j^*`$ be the largest element of $`B_\iota`$ that is at most $`j+A_j+1-\delta_j`$. It is the $`q_j`$-th element of $`B_\iota`$ after $`j`$ (or $`j`$ itself if $`q_j=0`$). So different $`j`$ with the same $`j^*`$ have different $`q_j`$. For each value of $`j^*`$ let $`\hat\jmath`$ be one of the $`j`$ with this value $`j^*`$ for which $`\delta_j`$ is least. Then

```math
\sum_{j\in B_\iota}2^{-A_j}\le\sum_{j^*}2^{-\delta_{\hat\jmath}}\sum_{q\ge0}2^{1-q}=4\sum_{j^*}2^{-\delta_{\hat\jmath}} . \tag{4.8}
```

*The tops form admissible sequences.* For $`j\in B_\iota`$ let $`\varrho_j=e^{u_I+3}`$, where $`u_I`$ is the top of the chosen run. Then $`\delta_j=\ell_G(\varrho_j)`$ is finite. We have $`H(\varrho_j)=1+H(u_I+3)`$, so by Lemma 11, part 2,

```math
2(j+A_j)+0.9\le H(\varrho_j)\le2(j+A_j)+3.3 .
```

Let $`j_1^*\lt j_2^*`$ be two values of $`j^*`$, and write $`1,2`$ for the indices $`\hat\jmath`$ that belong to them. The set $`J_1`$ contains no element of $`B_\iota`$, and it lies directly above $`j_1^*`$ in the sense that no element of $`B_\iota`$ is between them. So $`j_1+A_1-3\lt j_2^*\le j_2+A_2+1-\delta_2`$. This gives $`j_2+A_2-\delta_2\ge j_1+A_1-3`$, and

```math
H(\varrho_2)-2\delta_2\ge2(j_1+A_1)-5.1\ge H(\varrho_1)-8.4 .
```

Since $`\delta_2\ge8`$, also $`H(\varrho_2)\ge H(\varrho_1)+7.6`$. Apply this to three consecutive steps. So if we order the values of $`j^*`$ and take every third one, then $`H(\varrho)-2\delta\geq H(\varrho')+1`$ for consecutive members $`\varrho'\lt \varrho`$. That is, the $`\varrho`$ form at most three admissible sequences. For all of them $`H(\varrho_j)-2\delta_j\ge2(j+A_j-\delta_j)+0.9\ge2j-1.1\ge H(V)-4`$.

*The sum is small.* For $`h\gt 0`$ let $`\Sigma(h)`$ be the supremum of $`\sum_i2^{-\ell_G(r_i)}`$ over all finite admissible sequences with $`H(r_1)-2\ell_G(r_1)\ge h`$. Then $`\Sigma(h)\to0`$ as $`h\to\infty`$. Otherwise there is $`\varepsilon\gt 0`$ with $`\Sigma(h)\gt \varepsilon`$ for all $`h`$. Then we choose a finite admissible sequence with sum at least $`\varepsilon`$, then
another one with $`h`$ larger than $`1`$ plus the height of the last member of the first one, and so on. Together they form an infinite admissible sequence with infinite sum. This contradicts (ii).

By (4.7), (4.8) and the previous step, the probability of a good path with a failure is at most $`4\cdot4\cdot3\,\Sigma(H(V)-4)`$, which tends to $`0`$. $`\square`$

### 4.5 Two disjoint invariant sets

**Lemma 14 (stations coincide).** Let $`z_1\in\mathcal G_{V_1}`$, $`z_2\in\mathcal G_{V_2}`$ with $`f^p(z_1)=f^q(z_2)`$ for some $`p,q\ge0`$. Then there are $`m_1,m_2\geq 1`$ such that $`u^{(1)}_{m_1+i}=u^{(2)}_{m_2+i}`$ for all $`i\ge0`$, where $`u^{(j)}_k`$ are the levels of the stations of $`z_j`$.

*Proof.* Write the common orbit as $`\omega_t=f^{p+t}(z_1)=f^{q+t}(z_2)`$. Let $`T_1,T_2`$ be the sets of $`t\geq 0`$ that are station times of $`z_1`$, $`z_2`$. The next station time and the next state depend only on the current point. So it suffices to find $`t\in T_1\cap T_2`$. Take $`t\in T_1`$ larger than the first element of $`T_2`$. If $`t\notin T_2`$, then
$`t'\lt t\lt t'+n+1`$ for consecutive elements $`t'`$ and $`t'+n+1`$ of $`T_2`$, a left turn that lands at $`s_n`$. So $`|\omega_t-s_i|\le1`$ with $`i=t-t'-1\in\{0,\dots,n-1\}`$, by (g2) and Lemma 6. As $`t`$ is a station of $`z_1`$, $`|\lfloor\mathrm{Re}\,\omega_t\rfloor|\geq M_*`$. But $`\mathrm{Re}\,\omega_t\ge\sigma_i-1\gt -M_*+1`$. So the turn of
$`z_1`$ at time $`t`$ is a right turn, and $`t+1\in T_1`$. If $`t+1\notin T_2`$, repeat. After finitely many repetitions we reach $`t'+n+1\in T_1\cap T_2`$. $`\square`$

**End of the proof.** Let $`V_1=V`$ and $`V_2=2V`$ with $`V`$ large. By Lemma 13 there are compact sets $`A_j\subset\mathcal G_{V_j}`$ of positive area. Let $`B_j=\bigcup_{p,q\ge0}f^{-p}(f^q(A_j))`$. This is a Borel set, since each $`f^q(A_j)`$ is compact. If $`f^p(z)=f^q(a)`$ with $`a\in A_j`$, then $`f^{p}(f(z))=f^{q+1}(a)`$. If $`f(z)\in B_j`$ then clearly
$`z\in B_j`$. So $`f^{-1}(B_j)=B_j`$. Both sets have positive area. We claim $`B_1\cap B_2=\emptyset`$. Then $`B_1`$ is invariant and not null, and its complement contains $`B_2`$ and is not null. So $`f`$ is not ergodic.

Suppose $`z\in B_1\cap B_2`$. Then $`f^{p_1}(z)=f^{q_1}(z_1)`$ and $`f^{p_2}(z)=f^{q_2}(z_2)`$ with $`z_j\in A_j`$. So $`f^{p_2+q_1}(z_1)=f^{p_1+q_2}(z_2)`$, and Lemma 14 applies. Let $`t_*=u^{(1)}_{m_1}=u^{(2)}_{m_2}`$. There is no failure at $`k=0`$ for the horizon $`m_j`$. So $`|\mathcal D^{m_j}(t_*)-V_j|\le\gamma(V_j)`$ for $`j=1,2`$.

If $`m_1=m_2`$, then $`V\le\gamma(V)+\gamma(2V)`$, which is false for large $`V`$. If $`m_2\gt m_1`$, then $`\mathcal D^{m_2}(t_*)=\mathcal D^{m_2-m_1}(\mathcal D^{m_1}(t_*))\le\log(4V)`$, but it is at least $`2V-\gamma(2V)`$. This is false. If $`m_2\lt m_1`$, then there is no failure of the path of $`z_1`$ at $`k=m_1-m_2\ge1`$ for the horizon $`m_1`$. This gives
$`\mathcal D^{m_2}(t_*)\ge u^{(1)}_{k}-\gamma(u^{(1)}_k)\ge\frac12e^{0.99V}`$, but it is at most $`2V+\gamma(2V)`$. This is false. $`\square`$

## 5. Singular orbits with prescribed moduli

**Lemma 15.** Let $`k_n\ge k_1\ge10`$ be integers with $`k_n\to\infty`$ and $`\log k_{n+1}\le k_n`$ for $`n\ge1`$. Then there is $`\lambda`$ with $`f^n(0)=2\pi ik_n+\xi_n`$, $`|\xi_n-\log(k_{n+1}/k_1)|\le1`$, for all $`n\ge1`$. In particular
$`\big|\log|f^n(0)|-\log(2\pi k_n)\big|\le(1+\log k_{n+1})/k_n`$.

*Proof.* (This is Lemma 11.1 of Hexagon 2612.06509v1, with a short proof for completeness.) Let $`\mathcal X`$ be the complete metric space of sequences $`\xi`$ with $`|\xi_n-\log(k_{n+1}/k_1)|\le1`$, with the supremum distance. For $`\xi\in\mathcal X`$ we have
$`|\xi_n|\le1+\log k_{n+1}-\log k_1\le k_n`$, so $`|\xi_n/(2\pi ik_n)|\le1/(2\pi)`$. Put

```math
\Phi(\xi)_n=\log(k_{n+1}/k_1)+\mathrm{Log}\Big(1+\frac{\xi_{n+1}}{2\pi ik_{n+1}}\Big)-\mathrm{Log}\Big(1+\frac{\xi_1}{2\pi ik_1}\Big).
```

Each logarithm has modulus at most $`\frac{1/2\pi}{1-1/2\pi}\lt 0.2`$, so $`\Phi(\mathcal X)\subset\mathcal X`$. The derivative of each term is at most $`1/((2\pi-1)k_1)\lt 0.02`$, so $`\Phi`$ is a contraction. Let $`\xi`$ be the fixed point, $`s_n=2\pi ik_n+\xi_n`$ and $`\lambda=s_1`$. Then
$`e^{s_n}=e^{\xi_n}=s_{n+1}/s_1`$, so $`s_{n+1}=\lambda e^{s_n}`$, and $`s_1=f(0)`$. For the last claim, $`|\log|1+z||\le|z|/(1-|z|)\le1.2|z|`$ with $`|z|\le(1+\log k_{n+1})/(2\pi k_n)`$. $`\square`$

## 6. The construction for (i) implies (ii)

In Sections 6 to 8 we assume that (ii) fails. So there is an infinite admissible sequence $`(\tilde r_i)`$ with $`\sum_i2^{-\ell_G(\tilde r_i)}=\infty`$. We construct an ergodic $`f`$ with $`|s_n|\ge G(n)`$ for all large $`n`$.

**Width recursion.** For $`r_0\gt 0`$ and $`\ell\ge1`$ define

```math
t_k=e^{r_k/2},\qquad\omega_0=r_0^2,\qquad r_{k+1}=\exp(t_k-2r_k\omega_k),\qquad\omega_{k+1}=\exp(3r_k\omega_k)\qquad(0\le k\lt \ell). \tag{6.1}
```

**Lemma 16.** There is an absolute $`\rho_*`$ such that for $`r_0\ge\rho_*`$ and all $`k\le\ell`$:

1. $`\omega_k\le r_k^2`$, $`4r_k\omega_k\le t_k`$, and $`2L(r_{k+1})\le r_k\le3L(r_{k+1})`$ (the last for $`k\lt \ell`$),
2. for $`k\ge1`$, $`\omega_k\le M_{k-1}(r_k)/100`$ and $`\omega_k\le r_k^{1/16}`$, and $`\omega_k\geq(\log r_k)^6`$.

For every $`R`$ with $`L^\ell(R)\ge\rho_*`$ there is $`r_0\ge L^\ell(R)`$ with $`r_\ell=R`$.

*Proof.* Let $`\rho_*`$ be large. If $`\omega_k\le r_k^2`$, then $`4r_k\omega_k\le4r_k^3\le e^{r_k/2}=t_k`$. So $`t_k/2\le\log r_{k+1}\le t_k`$, and $`r_k=2\log t_k`$ lies between $`2L(r_{k+1})`$ and $`2L(r_{k+1})+2\log2\le3L(r_{k+1})`$. In particular the $`r_k`$ increase. This is 1, given
$`\omega_k\le r_k^2`$, which holds for $`k=0`$. For $`k=1`$ put $`s=\log r_1`$. Then $`\omega_1=\exp(3r_0^3)\le\exp(81(\log s)^3)\le e^{s/16}/100`$ for large $`s`$. This gives $`\omega_1\le r_1^{1/16}`$ and $`\omega_1\le M_0(r_1)/100`$. Let $`1\le k\lt \ell`$ and assume 2 for $`k`$ (so $`\omega_k\leq r_k^2`$). Let $`q=L(r_{k+1})`$. By Lemma 1,
$`r_k\omega_k\le3q\,M_{k-1}(3q)/100\le9q\,M_{k-1}(q)/100`$. So $`\omega_{k+1}\le\exp(0.27\,qM_{k-1}(q))\le\exp(qM_{k-1}(q))/100=M_k(r_{k+1})/100`$. Also $`M_k(r_{k+1})\le M_1(r_{k+1})=\exp((\log\log r_{k+1})^2)\le r_{k+1}^{1/16}`$. The lower bound is
$`\omega_{k+1}\ge\exp(3r_k)\ge\exp(6L(r_{k+1}))=(\log r_{k+1})^6`$ (as $`\omega_k\ge1`$). The domains are correct. Indeed $`L(r_{i+1})\ge r_i/3`$ and $`L(r/3-1)\ge L(r)-1`$ for large $`r`$, so by induction $`L^{k}(r_k)\ge r_0/3-1\ge e`$, which means $`r_k\in D_k`$.

The map $`r_0\mapsto r_\ell`$ is continuous on $`[\rho_*,\infty)`$ and unbounded. Since $`r_k\geq2L(r_{k+1})\ge L(r_{k+1})`$, we have $`r_0\ge L^\ell(r_\ell)`$. So the value at $`r_0=\rho_*`$ satisfies $`L^\ell(r_\ell)\le\rho_*\le L^\ell(R)`$, hence it is at most $`R`$. By the intermediate value theorem
some $`r_0\ge\rho_*`$ gives $`r_\ell=R`$, and then $`r_0\ge L^\ell(R)`$. $`\square`$

**Choice of the tops $`R_i`$ and depths $`\ell_i`$.** For an admissible sequence, $`H(\tilde r_{i+m})-2\ell_G(\tilde r_{i+m})\ge H(\tilde r_i)+m`$. So we can split $`(\tilde r_i)`$ into $`20`$ subsequences with gaps at least $`20`$ in place of $`1`$, and one of them has an infinite sum. Put $`R_i=\tilde r_i+1`$ and $`\ell_i=\ell_G(\tilde r_i)+1`$ for this subsequence, and drop finitely many terms. Then

```math
N_G(R_i-1)\ge M_{\ell_i-1}(R_i-1),\qquad H(R_i)-2\ell_i\ge H(R_{i-1})+16\ (i\ge2),\qquad\sum_i2^{-\ell_i}=\infty, \tag{6.2}
```

and $`H(R_1)-2\ell_1`$ is as large as we like. In particular $`R_i\in D_{\ell_i}`$.

**The target sequence $`Y_n`$.** Start with $`Y_1=R_0`$, a large number with $`H(R_0)+16\leq H(R_1)-2\ell_1`$, and put $`e_0=1`$. Let $`i\ge1`$, and suppose that $`Y_n`$ is defined for $`n\le e_{i-1}`$ with $`Y_{e_{i-1}}=R_{i-1}`$. Let $`r_0,\dots,r_\ell`$, $`\ell=\ell_i`$, be given by Lemma 16 with $`r_\ell=R_i`$. (They depend on $`i`$.) Then
$`r_0\ge L^\ell(R_i)`$ and $`H(r_0)\ge H(R_{i-1})+16`$. Define the next values in this order.

- *Junction.* $`z=e^{R_{i-1}/2}`$, at index $`e_{i-1}+1`$. Let $`w^{(0)}=r_0`$, $`w^{(j+1)}=2\log w^{(j)}`$, and let $`J`$ be the least $`j`$ with $`w^{(j)}\le e^{0.75z}`$. Since $`w^{(J)}=2\log w^{(J-1)}\gt 1.5z`$, we have $`1.5z\lt w^{(J)}\le e^{0.75z}`$. Since $`w^{(j)}\ge\log^{[j]}r_0`$, the height of $`r_0`$
  gives $`J\ge10`$. The next value is $`w^{(J)}`$, at index $`\alpha_i=e_{i-1}+2`$.
- *Stretch.* $`w^{(J-1)},\dots,w^{(1)},w^{(0)}=r_0`$. So $`Y_{n+1}=e^{Y_n/2}`$ here. Let $`p=p_i`$ be the index of $`r_0`$, so $`p=\alpha_i+J`$.
- *Levels.* $`t_0,r_1,t_1,r_2,\dots,t_{\ell-1}`$. So $`r_k`$ has index $`p+2k`$ and $`t_k`$ has index $`p+2k+1`$.
- *Plateau.* The value $`r_\ell=R_i`$, repeated $`\Pi_i=\lceil2\omega_\ell\rceil+3`$ times, at the indices $`p+2\ell,\dots,e_i`$.

**Lemma 17.** For large $`R_0`$:

1. $`Y_n`$ is non-decreasing, $`Y_{n+1}\le e^{0.75Y_n}`$ or $`Y_{n+1}=\exp(Y_n-2r_k\omega_k)`$ with $`Y_n=t_k`$. Outside plateaus $`Y_{n+1}\ge e^{Y_n/2}`$, except that $`Y_{\alpha_i}\ge1.5Y_{\alpha_i-1}`$.
2. $`e_i\le3\omega_{\ell}`$, where $`\omega_\ell`$ is the last width of cycle $`i`$. So $`e_i\le R_i^{1/8}`$.
3. $`Y_n\ge g(n)+1`$ for all large $`n`$.

*Proof.* 1. $`R_{i-1}\to z=e^{R_{i-1}/2}`$, $`z\to w^{(J)}\in(1.5z,e^{0.75z}]`$, $`t_k\to r_{k+1}=\exp(t_k-2r_k\omega_k)\ge e^{t_k/2}`$, by Lemma 16. The other steps are clear.
2. By induction $`e_{i-1}\le R_{i-1}\le\log R_i`$. The number of indices of cycle $`i`$ outside the plateau is at most $`5\log R_i`$, since $`Y`$ at least grows by the factor $`1.5`$ at each of these steps, and by more than the factor $`2`$ except once. By Lemma 16, $`\omega_\ell\ge(\log R_i)^6`$. So
$`e_i\le6\log R_i+2\omega_\ell+4\le3\omega_\ell`$, and $`\omega_\ell\le R_i^{1/16}`$.
3. By 2, Lemma 16, Lemma 1 and (6.2), $`e_i+2\le4\omega_\ell\le M_{\ell-1}(R_i)/25\le M_{\ell-1}(R_i-1)/10\lt  N_G(R_i-1)`$. So $`\hat g(n)\le R_i-1`$ for $`n\le e_i+2`$, and $`Y_n\ge g(n)+1`$ on the plateau of cycle $`i`$ and for $`n=e_i+1`$. Let now $`n=e_i+2+j`$, $`j\ge0`$, be in
cycle $`i+1`$ before or at the first index of its plateau. From $`\hat g(e_i+2)\le R_i-1`$ we get $`g(n)\le\exp^{[j]}(R_i-1)`$. (If $`\log^{[j]}g(n)`$ is not defined, then $`g(n)\le\exp^{[j-1]}(0)`$, which is smaller.) On the other hand $`Y_n\ge2\exp^{[j]}(R_i-1)+4`$. For $`j=0`$ this holds since $`Y_n\geq1.5e^{R_i/2}`$. If it holds for $`j`$, then
$`Y_{n+1}\ge e^{Y_n/2}\ge e^2\exp^{[j+1]}(R_i-1)\ge2\exp^{[j+1]}(R_i-1)+4`$. $`\square`$

Let $`k_n=\lceil e^{Y_n}/(2\pi)\rceil`$. By Lemma 17, $`k_n\ge k_1\geq 10`$ and $`\log k_{n+1}\le k_n`$ for large $`R_0`$. Lemma 15 gives $`\lambda`$ with

```math
|y_n-Y_n|\le\eta_n:=C(1+Y_{n+1})e^{-Y_n}\to0 . \tag{6.3}
```

So $`|s_n|\to\infty`$, and $`y_n\ge g(n)`$ for large $`n`$ by Lemma 17. That is, $`|s_n|\ge G(n)`$ for large $`n`$. We fix this $`\lambda`$. **It remains to prove that $`f`$ is ergodic.**

From now on we use the notation $`r_k,t_k,\omega_k,p,\alpha,e,\ell`$ for cycle $`i`$, and "$`i`$ large" depends on $`\lambda`$. We list what is used about $`y_n`$. By (6.3), $`\eta_n\le Ce^{-Y_n/5}`$ or, for $`Y_n=t_k`$, $`\eta_n\le Ce^{-2r_k\omega_k}`$. On a plateau, except at its last index, $`\eta_n\le e^{-R_i/2}`$. So for large $`n`$:

- (Y1) $`y_{n+1}=e^{y_n/2}+O(1)`$ for $`\alpha_i\le n\le p_i`$. (Here $`Y_{n+1}=e^{Y_n/2}`$, so $`\eta_n\le Ce^{-Y_n/2}`$ and $`e^{y_n/2}=Y_{n+1}(1+O(\eta_n))=Y_{n+1}+O(1)`$.) Also $`y_{p+2k+2}=r_{k+1}+O(1)`$, $`y_{p+2k+1}=t_k+O(1)`$.
- (Y2) $`b_n\le3y_n`$, except at indices of plateaus other than their first index. For all $`n\le e_i`$, $`b_n\le R_i^{9/8}`$. (At the junction $`b_{\alpha-1}\le2.1z`$ and $`b_\alpha\le y_\alpha+2.2z\le2.5y_\alpha`$.)
- (Y3) For large $`u`$, $`\#\{n:b_{n-1}\lt e^{u+5}\}\le e^{u/4}`$. Indeed let $`i`$ be the largest index with $`R_i\le e^{u+6}`$. The indices up to $`e_i`$ contribute at most $`R_i^{1/8}`$. After $`e_i`$ the $`b_n`$ are at least $`c'1.5^{n-e_i}`$ with a constant $`c'\gt 0`$, up to the first index of the next plateau, where
  $`b_n\ge R_{i+1}-1\gt e^{u+5}`$. So they contribute at most $`C(u+6)`$.

## 7. Dynamics for the constructed map

Let $`\mathcal T=\bigcup_i\{\alpha_i+1,\dots,p_i\}`$. Call $`X\in\mathbb Z`$, $`x=|X|\ge X_*`$ ($`X_*`$ a large constant), *balanced* if

- $`|x-y_n/2|\ge x^{1/4}`$ for all $`n\in\mathcal T`$, and
- if $`X\lt 0`$, then also $`|x-b_n|\ge x^{1/4}`$ for all $`n\geq n_1`$.

If $`X`$ is balanced, then $`u(X)\ge x^{1/4}-|c|`$, and for a left turn $`\tau=x-b_{n(x)-1}\ge x^{1/4}`$. (Both hold because $`b_{n(x)-1}\lt x\leq b_{n(x)}`$.)

**Lemma 18 (climb).** Let $`X`$ be balanced, $`x=|X|`$ large, $`(m,u)=\mathcal S(X)`$, $`w\sim\mu_{m,u}`$, $`X'=\lfloor\mathrm{Re}\,w\rfloor`$. Then with probability at least $`1-Ce^{-u/4}`$, $`X'`$ is balanced and $`|X'|\ge e^{u/2}\ge\exp(x^{1/4}/3)`$. More generally
$`P(X'\in\mathcal N)\le Ce^{-u/4}`$ for every state $`(m,u)`$ with $`\sigma_m\le e^{u+3}`$ and $`u`$ large, where $`\mathcal N`$ is the set of integers that are not balanced or have modulus less than $`e^{u/2}`$.

*Proof.* By (2.1), $`P(|X'|\le e^{u/2})\le Ce^{-u/2}`$ for every state. Let $`\sigma_m\le e^{u+3}`$. Then $`|X'|\le e^{u+4}`$ and only $`b_n`$, $`y_n/2`$ below $`e^{u+5}`$ matter. By (Y3) there are at most $`2e^{u/4}+C`$ of them (for $`y_n/2`$ with $`n\in\mathcal T`$ note that $`b_{n-1}\leq y_n/2`$). Each excludes a set of length at most $`Ce^{(u+5)/4}`$. By (2.1) the total
probability is at most $`Ce^{-u+u/4+u/4}=Ce^{-u/2}`$. Let now $`\sigma_m\gt e^{u+3}`$. Then $`m\ge1`$, $`X'\gt 0`$ and $`|X'-\sigma_m|\le e^{u+1}+1\le\sigma_m/7`$. Since $`\sigma_m=y_{m+1}-c`$, a failure of balance would need $`n\in\mathcal T`$ with $`y_n/2\in[0.8y_{m+1},1.2y_{m+1}]`$. But for $`n\in\mathcal T`$ the value $`y_n`$ is, by (Y1) and Lemma 17, either equal to $`y_{m+1}`$, or
at least $`e^{y_{m+1}/2}/2`$, or at most $`2\log(2 y_{m+1})`$. So there is no failure. $`\square`$

For invariant $`E`$ write $`q=q_E`$. By Lemmas 4 and 6, for balanced $`X`$ with $`x`$ large,

```math
\big|q(X)-\mathbf E\,q(X')\big|\le C\exp(-x^{1/4}). \tag{7.1}
```

**Lemma 19 (overshoot).** Let $`i`$ be large, $`X`$ balanced and $`x\le b_{\alpha_i}`$. Then $`|X'|\le y_{\alpha_i+2}/4`$.

*Proof.* Let $`\alpha=\alpha_i`$. For a right turn $`|X'|\le e^{x+C}\le e^{3y_\alpha+C}`$. For a left turn $`n(x)\le\alpha`$, $`u\le y_n+C`$ and $`|X'|\le e^{y_n+C}+y_{n+1}+C`$. By (Y1), $`y_{\alpha+2}\ge\exp(e^{y_\alpha/2}/3)`$, which is much larger. $`\square`$

**The stretch.** For $`\alpha_i+1\le n\le p_i+1`$ put $`\theta_n=\frac12y_n^{1/4}`$ and

```math
\Lambda_n=\{X\in\mathbb Z:\ 4y_{n-1}\le|X|\le\tfrac12y_n-\theta_n\}.
```

In this range $`y_n=e^{y_{n-1}/2}+O(1)`$ and $`b_{n-1}\le3y_{n-1}`$. Below, "whp" means with probability at least $`1-Ce^{-\theta_n/2}`$ (or $`1-Ce^{-y_{n-1}/8}`$ where $`y_{n-1}`$ is the scale of $`x`$). For the failure of a lower bound we use that $`P(|e^{t}\cos\varphi|\le\epsilon)\le\epsilon`$, by Lemma 3.

**Lemma 20.** Let $`i`$ be large, $`\alpha=\alpha_i`$, $`p=p_i`$, and let $`X`$ be balanced.

1. If $`X\in\Lambda_n`$, $`X\gt 0`$, $`\alpha+1\le n\le p`$, then $`X'\in\Lambda_{n+1}`$ whp.
2. If $`X\in\Lambda_n`$, $`X\lt 0`$, $`\alpha+1\le n\le p-1`$, then $`X'\in\Lambda_{n+2}`$ whp.
3. In 1 and 2, $`P(X'\lt 0)=\frac12+O(e^{-\theta_n/2})`$.
4. If $`b_\alpha\lt |X|\le y_{\alpha+2}/4`$, then with probability at least $`1-C\exp(-y_\alpha^{1/4}/8)`$ the chain is in $`\bigcup_{n=\alpha+1}^{\alpha+5}\Lambda_n`$, in a balanced state, at some time at most $`2`$, and before that time it is not in any $`\Lambda_n`$ of cycle $`i`$.

*Proof.* 1. Here $`(m,u)=(0,x+c)`$. Upper bound: $`|X'|\le e^{x+C}\le e^{y_n/2-\theta_n+C}\le\frac12y_{n+1}-\theta_{n+1}`$. Lower bound: whp $`|X'|\ge e^{3u/4}\ge e^{3y_{n-1}-C}\ge4y_n`$. (The failure probability is at most $`Ce^{-u/4}`$.)

2. $`b_{n-1}\le3y_{n-1}\lt x\le y_n/2\lt b_n`$, so $`n(x)=n`$ and $`u=b_n-x+c\in[\frac12y_n+\theta_n-C,\ y_n+C]`$. We have $`\mathrm{Re}\,w=\sigma_n+e^{u+t}\cos\varphi`$ with $`0\leq\sigma_n\le y_{n+1}+C\le e^{y_n/2}+C\le e^{u-\theta_n+C}`$. With probability at least $`1-e^{-\theta_n/2}`$,
$`|e^{u+t}\cos\varphi|\ge e^{u-\theta_n/2}`$, which exceeds $`2\sigma_n+2`$. Then $`|X'|\ge\frac12e^{u-\theta_n/2}\ge e^{y_n/2+\theta_n/2-C}\ge4y_{n+1}`$, and the sign of $`X'`$ is the sign of $`\cos\varphi`$. Also $`|X'|\le e^{y_n+C}\le\frac12y_{n+2}-\theta_{n+2}`$, since $`y_{n+2}\ge\exp(e^{y_n/2}/3)`$.

3. This follows from the symmetry of $`\cos\varphi`$, and in 1 from (2.1) for the rounding.

4. Let $`n=n(x)`$. Then $`n\in\{\alpha+1,\alpha+2\}`$, because $`b_{\alpha+2}\gt y_{\alpha+2}/4`$. If $`4y_{n-1}\le x\le y_n/2-\theta_n`$ then $`X\in\Lambda_n`$. Since $`X`$ is balanced and $`x^{1/4}\ge\theta_n`$ for $`x\ge y_n/2-\theta_n`$, only the following cases remain.

(i) $`b_{n-1}\lt x\lt 4y_{n-1}`$. For a right turn, $`|X'|\le e^{4y_{n-1}+C}\le\frac12y_{n+1}-\theta_{n+1}`$, and whp $`|X'|\ge e^{3u/4}\ge e^{3y_{n-1}/4-C}\ge4y_n`$ (note $`x\gt b_{n-1}\geq y_{n-1}`$ up to $`O(1)`$). So $`X'\in\Lambda_{n+1}`$. For a left turn $`u=b_n-x+c\in[y_n-4y_{n-1}-C,y_n+C]`$, and the proof of 2 gives $`X'\in\Lambda_{n+2}`$ whp.

(ii) $`\frac12y_n+\theta_n\le x\le b_n`$. For a right turn, $`|X'|\ge e^{u-\theta_n/2}\ge e^{y_n/2+\theta_n/2-C}\ge4y_{n+1}`$ whp and $`|X'|\le e^{3y_n+C}\le\frac12y_{n+2}-\theta_{n+2}`$. So $`X'\in\Lambda_{n+2}`$. For a left turn, $`u=b_n-x+c\le\frac12y_n-\theta_n+b_{n-1}+C`$, and $`b_{n-1}\le3y_{n-1}\le7\log y_n\le\theta_n/4`$. So
$`e^{u+1}\le e^{y_n/2-\theta_n/2}\le y_{n+1}/10`$. Hence $`X'\gt 0`$ and $`X'\in[0.8y_{n+1},1.2y_{n+1}]`$. This $`X'`$ is balanced and is in no $`\Lambda`$ of the cycle, and the next turn is a right turn. As before, $`|X''|\ge e^{3(X'+c)/4}\ge e^{0.6y_{n+1}-C}\ge4y_{n+2}`$ whp, and
$`|X''|\le e^{1.2y_{n+1}+C}\le\frac12y_{n+3}-\theta_{n+3}`$. So $`X''\in\Lambda_{n+3}`$.

Balance of the reached state holds up to the probability in Lemma 18, where $`u\ge x^{1/4}-|c|`$ and $`x\gt b_\alpha\ge y_\alpha-1`$. Since $`n+3\le\alpha+5\leq p-4`$, all indices are in the range of the stretch. $`\square`$

**Entry sets.** Let $`\mathcal E_i`$ be the set of balanced $`X\in\bigcup_{n=\alpha_i+1}^{\alpha_i+5}\Lambda_n`$. For $`X\in\mathcal E_i`$, $`|X|\gt y_{\alpha_i}\geq R_{i-1}`$. Let $`T_i`$ be the first time $`k`$ with $`X_k\in\mathcal E_i`$.

**Lemma 21.** Let $`X_0`$ be balanced with $`x_0=|X_0|\le b_{\alpha_i}`$, $`x_0\geq X_*`$ and $`i`$ large. Then $`T_i\lt \infty`$, all states before $`T_i`$ are balanced, and $`|X_k|\ge\exp(|X_{k-1}|^{1/4}/3)`$ for $`1\leq k\le T_i`$, outside an event of probability at most $`C\exp(-x_0^{1/4}/8)`$. The same holds for $`X_0\in\mathcal E_{i-1}`$. Moreover
$`|q(X_0)-\mathbf E\,q(X_{T_i})|\le C\exp(-x_0^{1/4}/8)`$, where $`q(X_{T_i})`$ is replaced by $`0`$ if $`T_i=\infty`$.

*Proof.* Apply Lemma 18 as long as $`|X_k|\le b_{\alpha_i}`$. The moduli increase like an iterated exponential, so the failure probabilities have a sum at most $`C\exp(-x_0^{1/4}/8)`$, and after finitely many steps $`|X_k|\gt b_{\alpha_i}`$. At the first such time $`|X_k|\le y_{\alpha_i+2}/4`$, by Lemma 19. Now use Lemma 20, part 4. The states in case (ii) there
also increase. An element of $`\mathcal E_{i-1}`$ has modulus at most $`y_{\alpha_{i-1}+5}\leq b_{\alpha_i}`$. The last claim follows from (7.1), summed along the path. $`\square`$

**Lemma 22 (merging).** There are probability measures $`\bar\pi_i`$ on $`\mathcal E_{i+1}`$ and numbers $`\epsilon_i`$ with $`\sum_i\epsilon_i\lt \infty`$ such that for every large $`i`$ and every $`X_0\in\mathcal E_i`$ the law of $`X_{T_{i+1}}`$ can be written as

```math
\vartheta_i\bar\pi_i+(1-\vartheta_i)\varrho_{X_0}+\text{error},\qquad\vartheta_i=2^{-\ell_i-5},
```

where $`\varrho_{X_0}`$ is a probability measure on $`\mathcal E_{i+1}`$ and the error is a signed measure of total mass at most $`\epsilon_i`$.

*Proof.* All errors below are bounded by $`C\exp(-R_{i-1}^{1/40})`$, and $`\sum_i`$ of this is finite. We do not repeat this.

*Step 1. The end of the stretch.* Start in $`\Lambda_n`$, $`\alpha+1\le n\le\alpha+5\le p-5`$. By Lemma 20 the index increases by $`1`$ (right turn) or $`2`$ (left turn), each with probability $`\frac12`$ up to small errors, independently of the past. (The sign of $`X_0`$ is given, all later signs are nearly fair.) Consider the first time when the index is at least $`p-2`$. It is then $`p-2`$ or $`p-1`$.
The sign of $`X`$ at that time is nearly fair given the past and given the index. In the first case a right turn leads to index $`p-1`$. So with probability at least $`\frac12-\text{error}`$ the chain visits $`\Lambda_{p-1}`$, and with probability at least $`\frac14-\text{error}`$ it does so with $`X\lt 0`$.

*Step 2. The base window.* For $`0\le k\lt \ell`$ let

```math
W_k=\{X\lt 0\text{ balanced}:\ 8r_k\le|X|\le r_k\omega_k\}.
```

Let $`X\in\Lambda_{p-1}`$ be balanced and $`X\lt 0`$. The proof of Lemma 20, part 2, with $`n=p-1`$ gives whp $`|X'|\ge e^{y_n/2+\theta_n/2-C}\ge8r_0`$, since $`r_0=e^{Y_{p-1}/2}`$, and $`|X'|\le e^{y_n+C}\le r_0^3=r_0\omega_0`$. So $`P(X'\in W_0)\ge\frac12-\text{error}`$.

*Step 3. From $`W_k`$ to $`W_{k+1}`$, $`0\le k\le\ell-2`$.* Let $`X\in W_k`$ and $`n=p+2k+1`$, the index of $`t_k`$. By (Y2), $`b_{n-1}\le3y_{n-1}\le4r_k\lt x\le r_k\omega_k\le t_k/4\lt b_n`$. So $`n(x)=n`$, and

```math
u=b_n-x+c\in[t_k-r_k\omega_k-C,\ t_k+C]. \tag{7.2}
```

Here $`0\le\sigma_n\le y_{n+1}+C\le r_{k+1}+C=\exp(t_k-2r_k\omega_k)+C\le e^{u-r_k\omega_k+C}`$. With probability at least $`1-e^{-r_k\omega_k/2}`$ we have $`|e^{u+t}\cos\varphi|\ge e^{u-r_k\omega_k/2}`$, and then $`|X'|\ge\frac12e^{u-r_k\omega_k/2}\ge\exp(t_k-\frac32r_k\omega_k-C)\ge8r_{k+1}`$, with sign equal to the sign of
$`\cos\varphi`$. Also $`|X'|\le e^{t_k+C}=r_{k+1}e^{2r_k\omega_k+C}\le r_{k+1}\omega_{k+1}`$. With Lemma 18 for the balance, $`P(X'\in W_{k+1})\ge\frac12-\text{error}`$.

*Step 4. The plateau.* Let $`X\in W_{\ell-1}`$, $`n_0=p+2\ell-1`$ the index of $`t_{\ell-1}`$, and $`R=R_i=r_\ell`$. As in Step 3, $`n(x)=n_0`$, (7.2) holds with $`k=\ell-1`$, and $`\sigma_{n_0}\le R+C\le e^{u-r_{\ell-1}\omega_{\ell-1}+C}`$. Let $`\kappa=e^{-r_{\ell-1}\omega_{\ell-1}/2}`$. So $`Re^{-u}\le C\kappa^2`$. Let $`h`$ be the
density of $`\Xi=-\mathrm{Re}\,w`$, $`w\sim\mu_{n_0,u}`$. By Lemma 3, $`\sup h\le e^{-u}`$ and $`\mathrm{Var}\,h\le2e^{-u}`$. We study the event $`\Xi\gt 0`$, a left turn at $`X'`$. Up to probability $`C\kappa`$ we have $`2b_{n_0+1}\leq\Xi`$ (as $`b_{n_0+1}\le4R`$) and $`\Xi\le e^{u+1}\leq R\omega_\ell\le b_{e-2}`$. (The
plateau has $`\Pi_i\ge2\omega_\ell+3`$ entries, each at least $`R-1`$.) So $`n(|X'|)`$ is an index $`n`$ with $`n_0+2\le n\le e-2`$. For these $`n`$, $`|y_n-R|\le\eta`$ and $`|\sigma_n-(R-c)|\le\eta`$, where $`\eta=e^{-R/2}`$.

Let $`I_n=(b_{n-1},b_n]`$. The integer cells of $`\Xi`$ that meet two intervals $`I_n`$ have total probability at most $`2\Pi_ie^{-u}\le Re^{-u}\le C\kappa`$, since $`\Pi_i\le2\omega_\ell+4\le R/2`$. We discard them. Let $`\bar h`$ be the function that is constant on the integer cells $`(j,j+1]`$ with the same cell means as $`h`$. Then $`\sup\bar h\le\sup h`$, $`\mathrm{Var}\,\bar h\le\mathrm{Var}\,h`$. For a cell inside $`I_n`$, the next state is
$`(n,b_n+X'+c)`$. So the state after it, $`X''=\lfloor\sigma_n+e^{b_n+X'+c+t}\cos\varphi\rfloor`$ with $`t`$ uniform on $`[0,1]`$, has the law $`\mathcal K_n(v)`$ of $`\lfloor\sigma_n+e^{v+c}\cos\varphi\rfloor`$ averaged over $`v=b_n+X'+t`$ in an interval of length $`1`$. Hence the law of $`X''`$ on the event of a left turn at $`X'`$ is, up to
total mass $`C\kappa`$,

```math
\sum_n\int_0^{y_n}\bar h(b_n-v)\,\mathcal K_n(v)\,dv .\tag{7.3}
```

Let $`\mathcal K(v)`$ be the law of $`\lfloor R-c+e^{v+c}\cos\varphi\rfloor`$. For $`v\ge0`$, $`\mathrm{TV}(\mathcal K_n(v),\mathcal K(v))\le C\eta^{1/2}`$, because the arcsine density $`\pi^{-1}(1-s^2)^{-1/2}`$ changes by at most $`C\eta^{1/2}`$ in $`L^1`$ under a translation by $`C\eta`$. Next

```math
\Big\|\int_0^{y_n}\bar h(b_n-v)\mathcal K(v)dv-\frac1{y_n}\int_{I_n}\bar h\cdot\int_0^{y_n}\mathcal K(v)dv\Big\|\le y_n\mathrm{Var}_{I_n}\bar h,\qquad\Big\|\frac1{y_n}\int_0^{y_n}\mathcal K(v)dv-\frac1R\int_0^R\mathcal K(v)dv\Big\|\le\frac{4\eta}{R}.
```

Sum over $`n`$. The first errors add up to at most $`2R\,\mathrm{Var}\,\bar h\le4Re^{-u}\le C\kappa`$. And $`\sum_n\int_{I_n}\bar h=P(\Xi\gt 0)+O(\kappa)=\frac12+O(\kappa)`$. So with

```math
\pi_i=\frac1{R_i}\int_0^{R_i}\mathcal K(v)\,dv,
```

the law of $`X''`$ on the event of a left turn at $`X'`$ equals $`\frac12\pi_i`$ up to total mass $`C(\kappa+\eta^{1/2})`$. **The measure $`\pi_i`$ does not depend on $`X`$, nor on $`X_0`$.**

*Step 5. Conclusion.* Multiply the probabilities of Steps 1 to 3. The errors along the path have a small sum. So the chain reaches $`W_{\ell-1}`$ along the described path with probability $`P_*\ge\frac14\cdot\frac12\cdot2^{-(\ell-1)}(1-o(1))\geq2^{-\ell-3}`$. By Step 4 the law of $`X''`$ on this path, with a left turn at $`X'`$, is $`\frac12P_*\pi_i`$ up to mass
$`P_*C(\kappa+\eta^{1/2})`$. All states visited so far have modulus at most $`R_i\omega_\ell+1\leq b_{\alpha_{i+1}}`$ and are outside $`\mathcal E_{i+1}`$, or are $`X''`$ itself. Given any $`X\in W_{\ell-1}`$, $`X''`$ is balanced up to a small probability, by Lemma 18 applied twice. By Step 4, $`\pi_i`$ gives at most twice this mass, plus $`C(\kappa+\eta^{1/2})`$, to unbalanced states. By Lemma 19, $`|X''|\le y_{\alpha_{i+1}+2}/4`$. So by Lemma 21 (and Lemma 20, part 4, if $`|X''|\gt b_{\alpha_{i+1}}`$) the chain
started from $`\pi_i`$ enters $`\mathcal E_{i+1}`$ outside a small probability. Let $`\bar\pi_i`$ be the normalised law of $`X_{T_{i+1}}`$ for the chain started from $`\pi_i`$. By the strong Markov property the law of $`X_{T_{i+1}}`$ for the chain started from $`X_0`$ is at least $`\frac12P_*\bar\pi_i`$ minus a small error, and it has total mass at least $`1`$ minus a small error, by Lemma 21. Since
$`\frac12P_*\ge2^{-\ell-4}\gt \vartheta_i`$, the claim follows. $`\square`$

## 8. End of the proof of Theorem 1

Let $`f`$ be the map of Section 6 and suppose that it is not ergodic. Let $`E`$ be invariant with $`|E|\gt 0`$ and $`|\mathbb C\setminus E|\gt 0`$, and $`q=q_E`$. Put

```math
\mathrm{osc}_i=\sup\{|q(X)-q(X')|:X,X'\in\mathcal E_i\}\le1 .
```

By Lemma 21, $`|q(X_0)-\mathbf Eq(X_{T_{i+1}})|\le C\exp(-R_{i-1}^{1/4}/8)`$ for $`X_0\in\mathcal E_i`$. With Lemma 22, for $`X_0,X_0'\in\mathcal E_i`$ the terms with $`\bar\pi_i`$ cancel. So

```math
\mathrm{osc}_i\le(1-\vartheta_i)\,\mathrm{osc}_{i+1}+\epsilon'_i,\qquad\sum_i\epsilon_i'\lt \infty .
```

Iterate this from $`i`$ to $`i'`$ and let $`i'\to\infty`$. Since $`\sum_i\vartheta_i=\infty`$ by (6.2), $`\prod_{l=i}^{i'}(1-\vartheta_l)\to0`$. Hence $`\mathrm{osc}_i\le\sum_{l\ge i}\epsilon'_l`$, and $`\mathrm{osc}_i\to0`$.

By Lemma 18 the set $`\mathcal N`$ of unbalanced integers satisfies the hypothesis of Lemma 8. Let $`U`$ be large. Lemma 8 for $`E`$ and for $`\mathbb C\setminus E`$ gives balanced $`X,\tilde X`$ with $`|X|,|\tilde X|\ge U`$, $`q(X)\ge\frac34`$ and $`q(\tilde X)\le\frac14`$. Choose $`i`$ with $`b_{\alpha_i}\ge\max(|X|,|\tilde X|)`$ and $`\mathrm{osc}_i\le\frac18`$. By Lemma 21,
$`q(X)`$ and $`q(\tilde X)`$ differ from averages of $`q`$ over $`\mathcal E_i`$ by at most $`C\exp(-U^{1/4}/8)\le\frac1{16}`$. So $`\frac12\le q(X)-q(\tilde X)\le\frac18+\frac18`$. This is a contradiction. So $`f`$ is ergodic, and (i) fails. $`\square`$

## 9. Proof of Theorem 2 and Corollary 3

**Theorem 2 (A).** We have $`M_j(r)\gt M_{j+1}(r)`$ for $`r\in D_{j+1}`$, because $`q^2\lt e^q`$ for $`q\ge e`$ and by induction. So the hypothesis gives $`\ell_G(r)\ge d(\lfloor H(r)\rfloor)`$ for large $`r`$. Let $`(r_i)`$ be an infinite admissible sequence, and write $`\ell_i=\ell_G(r_i)`$. Since $`d(k)\to\infty`$, $`\ell_i\ge1`$ for large $`i`$. The interval
$`(H(r_i)-2\ell_i,H(r_i)]`$ contains $`2\ell_i`$ integers $`k`$. (Its left end is at least $`H(r_{i-1})+1\gt 0`$.) They satisfy $`d(k)\le d(\lfloor H(r_i)\rfloor)\le\ell_i`$. So

```math
2^{-\ell_i}\le\frac{2\ell_i2^{-\ell_i}}{\ell_i+1}\le\sum_{H(r_i)-2\ell_i\lt k\le H(r_i)}\frac{2^{-d(k)}}{d(k)+1}.
```

The intervals are disjoint. So $`\sum_i2^{-\ell_i}\lt \infty`$, and Theorem 1 applies.

**Theorem 2 (B).** Here $`\ell_G(r)\le d(\lfloor H(r)\rfloor)`$ for large $`r`$. Let $`k_1`$ be large and let $`k_{i+1}`$ be the least integer $`k\gt k_i`$ with $`k-2d(k)\ge k_i+1`$. It exists because $`d(k)\le k/4`$. Take $`r_i`$ with $`H(r_i)=k_i`$. This sequence is admissible. Let $`k_i\le k\lt k_{i+1}`$ and $`e=d(k)`$. Then $`e\ge d(k_i)`$, and $`k\lt k_i+1+2e`$. So for each value $`e`$
there are at most $`1+2e`$ such $`k`$, and

```math
\sum_{k_i\le k\lt k_{i+1}}\frac{2^{-d(k)}}{d(k)+1}\le\sum_{e\ge d(k_i)}\frac{(1+2e)2^{-e}}{e+1}\le4\cdot2^{-d(k_i)}\leq4\cdot2^{-\ell_G(r_i)} .
```

The left sides have an infinite sum over $`i`$. So (ii) fails.

**Theorem 2 (B').** A sparse sequence of such $`r`$ is admissible and has an infinite sum.

**Corollary 3.** If $`G_1\le G_2`$ (for large $`n`$), then a bound by $`G_2`$ implies a bound by $`G_1`$. So forcing passes from $`G_1`$ to $`G_2`$, and failure of forcing passes from $`G_2`$ to $`G_1`$. The functions below are increasing with $`g(n+1)\le e^{g(n)}`$ for large $`n`$ (finitely many values of $`G`$ do not matter). So $`\hat g=g`$ and
$`N_G(r)`$ counts the $`n`$ with $`g(n)\le r`$. For each of them there is $`\lambda`$ with $`|s_n|\ge G(n)`$ for large $`n`$, by Lemma 15 with $`k_n=\lceil G(n)\rceil`$ (finitely many terms changed), since $`\log G(n+1)\leq G(n)/2`$. Write $`q=L(r)=\log\log r`$ and $`q_1=L(q)`$.

1. Let $`G(n)=E_3(\log n/(\log\log n)^C)`$ and let $`r`$ be large. Extend $`g`$ to real arguments and let $`g(\nu)=r`$. Then $`\log\nu/(\log\log\nu)^C=q`$, so $`\log\nu\le q(2\log q)^C`$. Also $`N_G(r)\le\nu`$. So $`N_G(r)\le\exp\big(q(2\log q)^C\big)`$. Let $`d(k)=\lceil2\log_2k\rceil`$ for large $`k`$. Then $`\sum2^{-d(k)}\lt \infty`$, and Theorem 2 (A) will apply. For $`j=d(\lfloor H(r)\rfloor)\geq2`$ we have
$`M_j(r)=\exp(qM_{j-1}(q))`$ and $`M_{j-1}(q)=\exp(q_1M_{j-2}(q_1))=(\log q)^{M_{j-2}(q_1)}`$. Since $`M_{j-2}(q_1)\ge\log q_1\to\infty`$, this exceeds $`(2\log q)^C`$. So $`N_G(r)\le M_j(r)`$ for large $`r`$. (The value of $`d`$ at small $`k`$ is irrelevant.) Since $`\exp(\exp(n^\alpha))=E_3(\alpha\log n)\ge E_3(\log n/\log\log n)`$ for large $`n`$, the
second statement follows.

2. Let $`G(n)=E_3(\log n\cdot\exp(-(\log\log\log n)^{1+\varepsilon}))`$ and let $`r`$ be large. Extend $`g`$ to real arguments and let $`g(\nu)=r`$. Then $`\log\nu=q\exp((\log\log\log\nu)^{1+\varepsilon})\ge q\exp(q_1^{1+\varepsilon})`$ because $`\log\nu\ge q`$. Also $`N_G(r)\ge\nu-1`$. So $`N_G(r)\ge\exp\big(q\exp(q_1^{1+\varepsilon})\big)-1`$. On the other hand
$`M_3(r)=\exp(qM_2(q))`$, $`M_2(q)=\exp(q_1M_1(q_1))`$ and $`M_1(q_1)=\exp((\log\log q_1)^2)\le\frac12q_1^{\varepsilon}`$. So $`N_G(r)\ge M_3(r)`$ for large $`r`$, and Theorem 2 (B') applies with $`j=3`$. For $`\beta\lt 1`$, $`(\log n)^\beta\le\log n\cdot\exp(-(\log\log\log n)^{2})`$ for large $`n`$, and $`\exp(n^\alpha)\leq E_3((\log n)^{1/2})`$ for large $`n`$.

3. Let $`\phi_\varepsilon(x)=\log_2x+(1+\varepsilon)\log_2\log_2\log_2x`$, which increases for large $`x`$. In the first case put $`d(k)=\lceil\phi_\varepsilon(k)\rceil`$ for large $`k`$. Then $`\ell_G(r)\ge d(\lfloor H(r)\rfloor)`$, so $`N_G(r)\leq M_{d-1}(r)`$ with $`d=d(\lfloor H(r)\rfloor)`$, and

```math
\sum_k\frac{2^{-(d(k)-1)}}{d(k)}\le\sum_k\frac{2}{k(\log_2\log_2k)^{1+\varepsilon}\log_2k}\lt \infty .
```

In the second case put $`d(k)=\lfloor\phi_0(k+1)\rfloor`$. Then $`\ell_G(r)\le d(\lfloor H(r)\rfloor)`$ and $`\sum_k2^{-d(k)}/(d(k)+1)\ge\sum_kc/(k\log_2k\,\log_2\log_2k)=\infty`$. Theorem 2 applies in both cases. $`\square`$

*Remark on the onset.* In part 2 the comparison $`M_1(q_1)\le\frac12q_1^{\varepsilon}`$ reads $`s^2\le\varepsilon e^s-\log2`$ with $`s=\log\log q_1`$. For $`\varepsilon=0.05`$ it holds from about $`s=6.9`$ on, that is, from about $`\log\log q=e^{963}`$ on, where $`q=\log\log r`$. This is a very late onset, and it is consistent with the statement, which claims no explicit threshold.

## 10. Remarks

- There is no slowest $`G`$ in the forcing class. Theorem 1 describes the class exactly, and Corollary 3 shows where its boundary lies.
- The hypothesis that some $`\lambda`$ satisfies the bound is used only for $`\hat g\lt \infty`$. For a function $`G`$ that no $`\lambda`$ satisfies, (i) is empty.
- The criterion concerns bounds. It does not decide ergodicity of a given $`f`$ whose orbit is above a bound that is not forcing.
- Theorem 1 does not use the results on regular speeds in Hexagon 2612.06509v1. It uses the idea of station sequences from there, and Lemmas 7 and 15 follow Lemmas 3.2 and 11.1 there. That preprint is AI-generated and has not been checked by an expert. Complete proofs of both lemmas are given here, so nothing in this text depends on it being right.
