# Strong Sobolev instability of zero for cubic NLS with convolution potentials in H^(2s-1), and in H^s on almost every irrational torus

## 0. Setting and results

The equation is $`-i\partial_t u=-\Delta u+W*u+|u|^2u`$ on the rectangle with periods $`2\pi`$ and $`2\pi/\omega`$.
Write $`u=\sum_{n\in\mathbb Z^2}u_n e^{i(n_1x_1+\omega n_2x_2)}`$. The convolution multiplies $`u_n`$ by a real number $`W_n`$.
Put $`\langle a,b\rangle_\omega=a_1b_1+\omega^2a_2b_2`$, $`|a|_\omega^2=\langle a,a\rangle_\omega`$ and $`\omega_n=|n|_\omega^2+W_n`$. In Fourier variables

(0.1) $`\quad -i\dot u_n=\omega_nu_n+\sum_{n_1-n_2+n_3=n}u_{n_1}\bar u_{n_2}u_{n_3}.`$

$`|n|`$ is the Euclidean length. The norm is $`\|u\|_{H^s}^2=\sum(1+|n|^2)^s|u_n|^2`$. $`W\in H^\sigma`$ means $`\sum(1+|n|^2)^\sigma|W_n|^2\lt \infty`$.
*Strong $`H^s`$ instability of 0* means: for all $`\mu,K\gt 0`$ there is a smooth datum with $`\|u(0)\|_{H^s}\le\mu`$ whose solution satisfies $`\|u(T)\|_{H^s}\ge K`$ at some finite $`T`$.

**Theorem 1 (the question).** Let $`s\gt 1`$ and let $`W\in H^{2s-1}`$ have real Fourier coefficients. Let $`\omega=1`$, or let $`\omega\gt 1`$ be irrational with infinitely many $`p/q`$ satisfying $`|\omega-p/q|\le c\,q^{-2-2s}`$ for some constant $`c`$. Then 0 is strongly $`H^s`$ unstable.

Since $`2s-1\lt 2s`$, the guarantee holds for every kernel in $`H^{2s}`$ and for every class $`H^\sigma`$ with $`2s-1\le\sigma\lt 2s`$. Every constant $`c`$ is allowed.

**Theorem 2 (irrational tori, stronger).** Let $`\omega\gt 1`$ be irrational and let $`W`$ have real Fourier coefficients. In each of the following cases 0 is strongly $`H^s`$ unstable.

- (a) $`1\lt s\le2`$, $`\omega`$ is not badly approximable, that is $`\liminf_{q\to\infty}q^2|\omega-p/q|=0`$, and $`W\in H^s`$.
- (b) $`s\gt 2`$, there is $`\tau\gt 2(s-2)/3`$ with $`|\omega-p/q|\le q^{-2-\tau}`$ for infinitely many $`p/q`$, and $`W\in H^{2s-1}`$.

The badly approximable numbers have measure zero, so (a) covers almost every $`\omega`$.

**Theorem 3 (square torus).** Let $`\omega=1`$, $`s\gt 1`$ and $`W\in H^{2s-1}`$ with real Fourier coefficients. Then 0 is strongly $`H^s`$ unstable.

*Theorem 1 follows from Theorems 2 and 3.* Let $`\omega`$ be irrational as in Theorem 1. If $`1\lt s\le2`$, then $`q^2|\omega-p/q|\le cq^{-2s}\to0`$ along the approximants and $`H^{2s-1}\subset H^s`$ because $`2s-1\gt s`$. So (a) applies. If $`s\gt 2`$, pick $`\tau`$ with $`2(s-2)/3\lt \tau\lt 2s`$. Then $`cq^{-2-2s}\le q^{-2-\tau}`$ for all large $`q`$. So (b) applies. $`\square`$

Theorem 2 is proved in Sections 1 to 5 and is self-contained. Theorem 3 is proved in Section 6. It uses the resonant set and the toy model orbit of Colliander, Keel, Staffilani, Takaoka and Tao (arXiv 0808.1742) as known results.

**Idea for irrational tori.** (See Section 7 for the relation to earlier work.) Take one background mode $`m`$ with a small amplitude $`A`$ and high modes with a much smaller amplitude $`\delta\sim Q^{-s}`$, where $`Q`$ is the size of the high frequencies. A quartet $`c+d=z+0`$ (labels relative to $`m`$) then acts as a three-wave interaction with rate $`A\delta`$, which is much faster than the four-wave rate $`\delta^2`$. The self-interaction of the background shifts this quartet by $`A^2`$. On an irrational torus the small number $`2\langle c,d\rangle_\omega`$ is not zero, and $`A`$ can be chosen to cancel all shifts exactly. This needs a set of right triangles that all have the same value $`\langle c,d\rangle_\omega`$. Section 1 constructs such a set. Section 2 solves the resulting cascade with a monotone quantity.

**Well-posedness.** In the variables $`w_n=e^{-i\omega_nt}u_n`$ the right side of (0.1) is a cubic map that is locally Lipschitz on $`\ell^1(\mathbb Z^2)`$ and continuous in $`t`$ (dominated convergence). So there is a unique local solution in $`\ell^1`$, and it continues as long as its $`\ell^1`$ norm stays bounded. For $`k\ge0`$ the weighted norm $`\sum(1+|n|)^k|u_n|`$ grows at most at the rate $`C_k\|u\|_{\ell^1}^2`$, since $`(1+|n|)^k\le C_k\sum_i(1+|n_i|)^k`$. Hence data that are trigonometric polynomials give smooth solutions as long as the $`\ell^1`$ norm is bounded. This is the case on all time intervals below. The mass $`\sum|u_n|^2`$ is conserved.

## 1. A chain of right triangles with one common product

Fix $`\kappa\gt 0`$. For real $`\alpha,\beta\neq0`$ define, as long as no denominator vanishes,

$`a_1=\alpha,\quad b_1=\beta,\quad a_{j+1}=a_j-\kappa/a_j,\quad b_{j+1}=b_j+\kappa/b_j\qquad(1\le j\lt J),`$

$`z_j=(a_j,b_j)\ (1\le j\le J),\qquad y_j=(-\kappa/a_{j-1},\ \kappa/b_{j-1})\ (2\le j\le J).`$

Then for $`2\le j\le J`$

(1.1) $`\quad z_j=z_{j-1}+y_j,\qquad z_{j-1}\cdot y_j=0,\qquad (z_{j-1})_2(y_j)_2=\kappa.`$

So $`0,z_{j-1},z_j,y_j`$ are the vertices of a rectangle $`R_j`$. Let $`G=\{0,z_1,\dots,z_J,y_2,\dots,y_J\}`$.

**Lemma 1.** For all $`(\alpha,\beta)`$ outside a set of measure zero, the $`2J`$ points of $`G`$ are distinct and the following holds. If $`u,v,w\in G`$, $`u\ne v`$, $`w\neq v`$ and $`(u-v)\cdot(w-v)=0`$, then $`v`$ is a vertex of some $`R_j`$ and $`u,w`$ are its two neighbours in $`R_j`$.

*Proof.* Consider the first coordinates as rational functions of $`\alpha`$. They are $`0`$, $`a_j`$ and $`e_j:=-\kappa/a_{j-1}=a_j-a_{j-1}`$. Two facts are used.

(F1) As $`\alpha\to\infty`$, $`a_j=\alpha-(j-1)\kappa/\alpha+O(\alpha^{-3})`$ and $`e_j=-\kappa/\alpha+O(\alpha^{-3})`$.

(F2) For each $`i`$ there is a real $`\alpha_i`$ with $`a_i(\alpha_i)=0`$ and $`a_1,\dots,a_{i-1}`$ finite and nonzero at $`\alpha_i`$. Indeed $`\alpha_1=0`$, and $`t\mapsto t-\kappa/t`$ maps $`\mathbb R\setminus\{0\}`$ onto $`\mathbb R`$, so nonzero preimages can be taken successively, starting from a nonzero preimage of 0. At $`\alpha_i`$ all $`a_j`$ with $`j\gt i`$ have a pole, because the map sends $`0`$ and $`\infty`$ to $`\infty`$. Also at $`\alpha_i`$: $`e_{i+1}=\infty`$, $`e_j=0`$ for $`j\gt i+1`$, and $`e_j`$ is finite and nonzero for $`2\le j\le i`$.

These functions are pairwise distinct. For $`a_i,a_j`$ and for $`a_i`$ against $`0`$ or $`e_j`$ use (F1). For $`e_i,e_j`$ with $`i\lt j`$ evaluate at $`\alpha_{i-1}`$, where $`e_i=\infty`$ and $`e_j=0`$.

*Claim.* Let $`u,v,w`$ be such functions with $`u\ne v\ne w`$. If $`P=(u-v)(w-v)`$ is constant, then $`\{u,w\}`$ are the neighbours of $`v`$ in some $`R_j`$ (or rather their first coordinates).

$`P`$ is not the zero function, so the constant is nonzero. By (F1) a difference of $`a_i`$ with $`0`$ or $`e_j`$ has order $`\alpha`$, the differences $`a_i-a_j`$ and $`0-e_j`$ have order $`1/\alpha`$, and $`e_i-e_j`$ has order at most $`\alpha^{-3}`$. So one factor has order $`\alpha`$ and the other has order $`1/\alpha`$. There are two cases, up to exchanging $`u`$ and $`w`$.

*Case A: $`u=a_i`$ and $`\{v,w\}=\{0,e_j\}`$.* If $`v=0`$, then $`P=a_ie_j=-\kappa a_i/a_{j-1}`$. This is constant only if $`a_i/a_{j-1}`$ is constant, and by (F1) this constant is 1. So $`i=j-1`$, and this is the corner of $`R_j`$ at $`0`$. If $`v=e_j`$, then $`P=-(a_i-e_j)e_j\to\kappa`$ at infinity, so $`a_i-e_j=-\kappa/e_j=a_{j-1}`$ and $`a_i=a_j`$. This is the corner of $`R_j`$ at $`y_j`$.

*Case B: $`v=a_i`$, $`w=a_k`$ with $`k\ne i`$, and $`u\in\{0,e_j\}`$.* By (F1) the constant is $`c=(k-i)\kappa`$.

- $`k\gt i`$. At $`\alpha_{k-1}`$ we have $`a_k=\infty`$ and $`a_i`$ finite, so $`w-v`$ has a pole. Since $`P`$ is constant, $`u-v`$ must vanish there, that is $`u`$ is finite at $`\alpha_{k-1}`$ and $`u=a_i`$. This already excludes $`u=e_k`$: by (F2) $`e_k`$ has a pole at $`\alpha_{k-1}`$, so both factors, and hence $`P`$, would have a pole.
  If $`u=0`$, then $`a_i(\alpha_{k-1})=0`$, so $`i=k-1`$. This is the corner of $`R_k`$ at $`z_{k-1}`$.
  Let $`u=e_j`$. At $`\alpha_i`$ we have $`a_i=0`$ and $`a_k=\infty`$, so $`e_j(\alpha_i)=0`$ and hence $`j\gt i+1`$.
  If $`k=i+1`$, then $`w-v=-\kappa/a_i`$ and $`P=\kappa-\kappa e_j/a_i`$ must equal $`c=\kappa`$. So $`e_j=0`$, which is false.
  If $`k\gt i+1`$, then $`a_i(\alpha_{k-1})`$ is finite and nonzero, so $`e_j(\alpha_{k-1})`$ is finite and nonzero and $`j\le k-1`$. At $`\alpha_{j-1}`$, where $`i\lt j-1\lt k`$, we have $`e_j=\infty`$, $`a_i`$ finite and $`a_k=\infty`$. So $`P`$ has a pole there, which is false.
- $`k\lt i`$. At $`\alpha_{i-1}`$ we have $`a_i=\infty`$ and $`a_k`$ finite. So $`w-v=\infty`$ and $`u-v`$ must vanish there, which forces $`u=\infty`$ at $`\alpha_{i-1}`$. This excludes $`u=0`$ and gives $`u=e_i`$, since $`e_j`$ is infinite at $`\alpha_{i-1}`$ only for $`j=i`$. Then $`u-v=-a_{i-1}`$ and
  $`P=-a_{i-1}(a_k-a_i)=a_{i-1}(a_{i-1}-a_k)-\kappa`$, because $`a_i=a_{i-1}-\kappa/a_{i-1}`$. If $`k=i-1`$, this is the corner of $`R_i`$ at $`z_i`$. If $`k\lt i-1`$, then at $`\alpha_{i-2}`$ we have $`a_{i-1}=\infty`$ and $`a_k`$ finite, so $`P`$ has a pole, which is false.

This proves the claim.

Now let $`u,v,w\in G`$ with $`u\neq v\neq w`$ not be of the stated form. Then $`(u-v)\cdot(w-v)=P(\alpha)+R(\beta)`$, where $`P`$ is a nonconstant rational function by the claim. For each $`\beta`$ it vanishes for finitely many $`\alpha`$ only. Two points of $`G`$ coincide only for finitely many $`\alpha`$. There are finitely many triples, so the exceptional set has measure zero by Fubini. $`\square`$

**Lemma 2.** Let $`\kappa=2`$ and $`J\ge4`$. There are rational $`\alpha,\beta`$ for which the conclusion of Lemma 1 holds and

(1.2) $`\quad |z_1|^2,|z_2|^2,|y_j|^2\le11\ (2\le j\le J),\qquad |z_j|^2\ge3j\ (1\le j\le J).`$

*Proof.* For $`\alpha=1`$ we have $`a_j=(-1)^{j-1}`$. By continuity $`0.9\le|a_j|\le1.1`$ for all $`j\le J`$ if $`\alpha`$ is close enough to 1. Take $`\beta\in[1.9,2.1]`$. Then $`b_{j+1}^2=b_j^2+4+4/b_j^2\ge b_j^2+4`$, so $`b_j^2\ge3.61+4(j-1)\ge3j`$. Also $`|z_1|^2\le1.21+4.41`$, $`b_2\le3.06`$ and $`|z_2|^2\le1.21+9.37`$. Finally $`|y_j|^2\le(2/0.9)^2+(2/1.9)^2\lt 7`$. The set of admissible $`(\alpha,\beta)`$ contains an open set, and its rational points are not contained in the exceptional set. Indeed, for each of the finitely many bad triples fix a rational $`\beta`$ in the interval and exclude finitely many $`\alpha`$. $`\square`$

**Integer version.** Let $`D\ge1`$ be a common denominator of the coordinates of $`G`$ and replace $`G`$ by $`DG\subset\mathbb Z^2`$. All statements on right angles are unchanged, and the common product becomes the integer $`\kappa_0=2D^2`$. If we exchange the two coordinates, then the product of the second coordinates becomes $`-\kappa_0`$, because $`z_{j-1}\cdot y_j=0`$. So both signs $`\pm\kappa_0`$ are available, with the same lengths. From now on $`G\subset\mathbb Z^2`$ is such an integer set, with $`x_{z_j},x_{y_j}`$ written again as $`z_j,y_j`$, and $`(z_{j-1})_2(y_j)_2=\varsigma\kappa_0`$ for all $`j`$, $`\varsigma\in\{1,-1\}`$.

## 2. The cascade

Consider for $`J\ge4`$ the real system

(2.1) $`\quad Z_j'=Z_{j-1}Y_j-Z_{j+1}Y_{j+1}\ (1\le j\le J),\qquad Y_j'=-Z_{j-1}Z_j\ (2\le j\le J),`$

where terms with an index outside the range are omitted. Initial data: $`Z_1=Z_2=Y_2=2^{-1/2}`$, $`Z_j=0`$ and $`Y_j=1`$ for $`j\ge3`$.

**Lemma 3.** The solution is global. For all $`t`$, $`\sum_jZ_j^2=1`$ and $`Y_j^2=1-\sum_{i\ge j}Z_i^2=\sum_{i\lt j}Z_i^2`$. At $`t_*=(J-2)/(4e)`$ we have $`\sum_jjZ_j(t_*)^2\ge J/40`$. Hence $`\sum_jj^sZ_j(t_*)^2\ge(J/40)^s`$ for $`s\ge1`$.

*Proof.* From (2.1), $`\frac{d}{dt}\sum_{i\ge j}Z_i^2=2Z_{j-1}Z_jY_j`$ (zero for $`j=1`$) and $`\frac{d}{dt}Y_j^2=-2Z_{j-1}Z_jY_j`$. The initial values give both identities, and the solution is bounded, hence global. In particular $`|Y_j|\le1`$. Put

$`X=\sum_{j=1}^JjZ_j^2,\qquad F=\sum_{j=2}^JY_jZ_{j-1}Z_j.`$

Then $`X'=\sum_{j\ge2}(j-(j-1))\,2Y_jZ_{j-1}Z_j=2F`$. In $`F'`$ the terms $`Y_jY_{j-1}Z_{j-2}Z_j`$ ($`3\le j\le J`$) and $`-Y_jY_{j+1}Z_{j-1}Z_{j+1}`$ ($`2\le j\le J-1`$) cancel after a shift of the index. What is left is

$`F'=\sum_{j=2}^JY_j^2(Z_{j-1}^2-Z_j^2)-\sum_{j=2}^JZ_{j-1}^2Z_j^2.`$

The first sum equals $`Y_2^2Z_1^2+\sum_{j=2}^{J-1}(Y_{j+1}^2-Y_j^2)Z_j^2-Y_J^2Z_J^2`$. Here $`Y_2^2=Z_1^2`$, $`Y_{j+1}^2-Y_j^2=Z_j^2`$ and $`Y_J^2=1-Z_J^2`$. So

(2.2) $`\quad F'=\sum_{j=1}^JZ_j^4-\sum_{j=2}^JZ_{j-1}^2Z_j^2-Z_J^2\ \ge\ -Z_J^2,`$

because $`Z_{j-1}^2Z_j^2\le\frac12(Z_{j-1}^4+Z_j^4)`$.

*Finite speed.* Since $`|Y_j|\le1`$, the vector $`(|Z_j|)`$ is dominated by the solution of the linear system $`\zeta_j'=\zeta_{j-1}+\zeta_{j+1}`$ with the same initial data. So $`|Z_j(t)|\le\sum_{k\ge j-2}(2t)^k/k!`$ for $`j\ge3`$, since $`k`$ steps are needed to reach $`j`$ from $`\{1,2\}`$ only if $`k\ge j-2`$, and each step at most doubles the maximum. For $`t\le t_*`$ and $`k\ge J-2`$ we have $`(2t)^k/k!\le(2te/k)^k\le2^{-k}`$. Hence $`|Z_J(t)|\le2^{3-J}`$ and $`\int_0^{t_*}Z_J^2\,dt\le\frac{J-2}{4e}4^{3-J}\le\frac{1}{8e}\lt 0.05`$. (The expression decreases in $`J\ge4`$ and equals $`1/(8e)`$ at $`J=4`$.)

Since $`F(0)=2^{-3/2}\gt 0.35`$, we get $`F\ge0.3`$ on $`[0,t_*]`$ and $`X(t_*)\ge0.6\,t_*\ge0.055(J-2)\ge J/40`$, because $`J-2\ge J/2`$. The last statement is Jensen's inequality for the probability weights $`Z_j^2`$. $`\square`$

**Complex form.** Let $`Z,Y`$ solve (2.1) and put $`\hat f_{z_j}=i^jZ_j`$, $`\hat f_{y_j}=Y_j`$. Then

(2.3) $`\quad \hat f_{z_j}'=i\hat f_{z_{j-1}}\hat f_{y_j}+i\hat f_{z_{j+1}}\overline{\hat f_{y_{j+1}}},\qquad \hat f_{y_j}'=i\hat f_{z_j}\overline{\hat f_{z_{j-1}}}.`$

Indeed $`i\cdot i^{j-1}=i^j`$, $`i\cdot i^{j+1}=-i^j`$ and $`i\cdot i^j\cdot\overline{i^{j-1}}=i\cdot i=-1`$.

## 3. The transfer proposition

Fix $`\omega\gt 1`$ irrational, $`s\gt 1`$, $`W`$ real with $`W_n\to0`$, an integer chain set $`G`$ as in Section 1, and $`\delta_0\gt 0`$. Consider sequences (index $`k`$ suppressed) of positive integers $`p,q,h`$ and of $`m\in\mathbb Z^2`$. Put

$`Q=hq,\quad L=\mathrm{diag}(hp,hq),\quad \varepsilon=\omega^2q^2-p^2,\quad \delta=\delta_0Q^{-s}.`$

For $`x,x'\in\mathbb Z^2`$

(3.1) $`\quad \langle Lx,Lx'\rangle_\omega=h^2p^2\,x\cdot x'+h^2\varepsilon\,x_2x_2'.`$

By (3.1) and Section 1, $`2\langle Lz_{j-1},Ly_j\rangle_\omega=2\varsigma\kappa_0h^2\varepsilon=:B`$ for every $`j`$.

**Hypotheses.** As $`k\to\infty`$: $`q\to\infty`$, $`p/q\to\omega`$, $`h^2\varepsilon`$ is bounded, $`A^2:=B+W_m\gt 0`$, and

- (H1) $`A\to0`$, $`\ A^3Q^{s-2}\to0`$, $`\ Q^{-s}/A\to0`$,
- (H2) $`|m|/Q\to0`$,
- (H3) $`\max_{x\in G\setminus\{0\}}|W_{m+Lx}|=o(AQ^{-s})`$,
- (H4) $`2|l|_\omega^2+W_{m+l}+W_{m-l}-2W_m\ge|l|^2`$ for all $`l\in\mathbb Z^2\setminus\{0\}`$.

*Remark on (H4).* Let $`|W_n|\le1/4`$ for $`|n|\ge r_0`$ and $`S=\sup|W_n|`$. Then (H4) holds if $`|m|\ge r_0+2S^{1/2}`$. Indeed $`|l|_\omega\geq|l|`$. If $`|l|^2\ge4S`$, use $`|W_{m+l}+W_{m-l}-2W_m|\le4S`$. If $`|l|^2\lt 4S`$, then $`|m\pm l|\ge r_0`$ and the sum of the $`W`$ terms is at least $`-1\ge-|l|^2`$.

**Proposition 4.** Under these hypotheses let $`u(0)`$ have the Fourier coefficients $`u_m=A`$, $`u_{m+Lx}=\delta\hat f_x(0)`$ for $`x\in G\setminus\{0\}`$, and zero otherwise. Then for every fixed $`\tau_*\gt 0`$ and all large $`k`$ the solution exists up to time $`t=\tau_*/(2A\delta)`$, and at this time $`|u_{m+Lx}|=\delta(|\hat f_x(\tau_*)|+o(1))`$ for all $`x\in G\setminus\{0\}`$.

*Proof.* **Step 1 (equations around the background).** Write $`\rho=|u_m|`$. As long as $`\rho\gt 0`$ write $`u_m=\rho e^{i\varphi}`$ and $`u_{m+l}=e^{i\varphi}e^{2i\langle m,l\rangle_\omega t}g_l`$ for $`l\ne0`$. In (0.1) the relation $`n_1-n_2+n_3=n`$ becomes $`l_1-l_2+l_3=l`$, so the phases $`e^{2i\langle m,l\rangle_\omega t}`$ cancel. Sort the terms by the number of labels $`l_i`$ that vanish. For $`l\neq0`$ the cubic term is, after removing the phases,

$`2\rho^2g_l+\rho^2\bar g_{-l}+\rho\,\mathsf q_l(g)+\mathsf T_l(g),\qquad \mathsf q_l(g)=\sum_{a+b=l}g_ag_b+2\sum_{a-b=l}g_a\bar g_b,`$

where $`a,b\ne0`$ and $`\mathsf T`$ is the cubic sum over nonzero labels. For $`l=0`$ it is $`\rho^3+2\rho\sum|g_a|^2+\rho\sum g_ag_{-a}+\mathsf T_0(g)`$. The real part of the equation for $`u_m`$ gives $`\dot\varphi=\omega_m+\rho^2+r(g)`$ with $`|r(g)|\le3\|g\|_{\ell^1}^2+\|g\|_{\ell^1}^3/\rho`$. Since $`\omega_{m+l}-\omega_m-2\langle m,l\rangle_\omega=|l|_\omega^2+W_{m+l}-W_m`$, we get

$`-i\dot g_l=(|l|_\omega^2+W_{m+l}-W_m+\rho^2)g_l+\rho^2\bar g_{-l}+\rho\,\mathsf q_l(g)+\mathsf T_l(g)-r(g)g_l.`$

Mass conservation gives $`\rho^2=A^2+\|g(0)\|_{\ell^2}^2-\|g\|_{\ell^2}^2`$. Let $`\mathcal X(t)`$ be the maximum of $`\|g\|_{\ell^1}`$ on $`[0,t]`$. As long as $`\mathcal X\le A/2`$ we have $`\rho\ge A/2`$, $`|\rho-A|\le\mathcal X^2/A`$ and

(3.2) $`\quad -i\dot g_l=E_lg_l+A^2\bar g_{-l}+N_l,\quad E_l=|l|_\omega^2+W_{m+l}-W_m+A^2,\quad N=A\,\mathsf q(g)+\mathrm{Rem},\quad\|\mathrm{Rem}\|_{\ell^1}\le C\mathcal X^3,`$

with an absolute constant $`C`$.

**Step 2 (removing the linear coupling).** Let $`D_l=\frac12(E_l+E_{-l})`$. By (H4), $`D_l\ge A^2+|l|^2/2`$. So $`\Delta_l=(D_l^2-A^4)^{1/2}\ge|l|^2/2`$ and

$`c_l:=\frac{D_l-\Delta_l}{A^2}=\frac{A^2}{D_l+\Delta_l}\in\Big(0,\frac{A^2}{|l|^2}\Big],\qquad c_l=c_{-l},\qquad c_l^2A^2-c_l(E_l+E_{-l})+A^2=0.`$

Put $`g_l^+=g_l+c_l\bar g_{-l}`$ and $`\nu_l=E_l-c_lA^2`$. From (3.2) and the quadratic equation for $`c_l`$,

(3.3) $`\quad \dot g_l^+=i\nu_lg_l^++i(N_l-c_l\overline{N_{-l}}),\qquad g_l=\frac{g_l^+-c_l\overline{g_{-l}^+}}{1-c_l^2},\qquad|\nu_l-E_l|\le\frac{A^4}{|l|^2}.`$

For large $`k`$, $`c_l\le A^2\leq1/2`$, so $`g\mapsto g^+`$ and its inverse are bounded on $`\ell^1`$, uniformly in $`k`$.

**Step 3 (slow time).** Let $`\tau=2A\delta t`$ and $`g_l^+=\delta e^{i\nu_lt}f_l(\tau)`$. Then $`f'=\mathsf B(\tau,f)+\mathsf R`$, where $`\mathsf B(\tau,f)_l=\frac i2e^{-i\nu_lt}\big(\mathsf q_l(\gamma)-c_l\overline{\mathsf q_{-l}(\gamma)}\big)`$ and $`\gamma=g/\delta`$ is expressed by $`f`$ through (3.3). As long as $`\|f\|_{\ell^1}\le M`$ on $`[0,\tau]`$, with $`M`$ fixed, we have $`\mathcal X\le C_M\delta`$. This is below $`A/2`$ for large $`k`$ by (H1), and $`\|\mathsf R\|_{\ell^1}\le C_M\delta^3/(A\delta^2)=C_M\delta/A\to0`$. Moreover $`\mathsf B`$ is quadratic with $`\|\mathsf B(\tau,f)-\mathsf B(\tau,\tilde f)\|_{\ell^1}\le C(\|f\|_{\ell^1}+\|\tilde f\|_{\ell^1})\|f-\tilde f\|_{\ell^1}`$.

**Step 4 (the approximate solution).** View $`\hat f`$ of (2.3) as a sequence supported on $`L(G\setminus\{0\})`$, $`\hat f_{Lx}:=\hat f_x`$. We claim

(3.4) $`\quad \sup_{\tau\le\tau_*}\Big\|\int_0^\tau\big(\mathsf B(\sigma,\hat f(\sigma))-\hat f'(\sigma)\big)d\sigma\Big\|_{\ell^1}\to0.`$

For large $`k`$ we have $`p\ge q`$, so nonzero vectors of $`L\mathbb Z^2`$ have length at least $`Q`$. For $`f=\hat f`$ all labels that occur lie in $`L\mathbb Z^2\setminus\{0\}`$, so every factor $`c`$ is at most $`A^2/Q^2`$. So, up to an error $`O(A^2Q^{-2})`$ in $`\ell^1`$, $`\mathsf B(\tau,\hat f)`$ is the finite sum of the terms

- $`\frac i2\hat f_a\hat f_be^{i(\nu_a+\nu_b-\nu_{a+b})t}`$ at the label $`a+b\ne0`$,
- $`i\hat f_a\overline{\hat f_b}e^{i(\nu_a-\nu_b-\nu_{a-b})t}`$ at the label $`a-b\neq0`$,

with $`a=Lx`$, $`b=Lx'`$ and $`x,x'\in G\setminus\{0\}`$.

*Terms at $`a+b`$.* The phase speed is $`\nu_a+\nu_b-\nu_{a+b}=-2\langle a,b\rangle_\omega+O(1)`$. If $`x\cdot x'\ne0`$, then by (3.1) its modulus is at least $`2h^2p^2-O(1)\ge Q^2`$ for large $`k`$. (This includes $`x=x'`$.) If $`x\cdot x'=0`$, then Lemma 1 with the corner $`v=0`$ gives $`\{x,x'\}=\{z_{j-1},y_j\}`$ and $`a+b=Lz_j`$. In this case, by (3.3) and (H3),

$`\nu_a+\nu_b-\nu_{a+b}=-2\langle a,b\rangle_\omega+A^2-W_m+(W_{m+a}+W_{m+b}-W_{m+a+b})+O(A^4Q^{-2})=o(AQ^{-s}),`$

because $`A^2=B+W_m`$ and $`B=2\langle a,b\rangle_\omega`$, and because $`A^4Q^{-2}=A\,Q^{-s}\cdot A^3Q^{s-2}`$. Since $`t=\tau/(2A\delta)\le\tau_*Q^s/(2A\delta_0)`$, the phase is $`o(1)`$ uniformly in $`\tau\le\tau_*`$. The two orders of $`\{a,b\}`$ give $`i\hat f_{z_{j-1}}\hat f_{y_j}`$ at $`z_j`$.

*Terms at $`a-b`$.* Here $`\nu_a-\nu_b-\nu_{a-b}=2\langle b,a-b\rangle_\omega+O(1)`$. If $`x'\cdot(x-x')\ne0`$, the modulus is again at least $`Q^2`$. If $`x'\cdot(x-x')=0`$ with $`x\ne x'`$, then $`0`$ and $`x`$ are seen from $`x'`$ under a right angle. By Lemma 1, $`x'`$ is a vertex of some $`R_j`$ adjacent to $`0`$, so $`x'\in\{z_{j-1},y_j\}`$ and $`x=z_j`$. The phase is minus the one of the previous case, hence $`o(1)`$. The terms are $`i\hat f_{z_j}\overline{\hat f_{y_j}}`$ at $`z_{j-1}`$ and $`i\hat f_{z_j}\overline{\hat f_{z_{j-1}}}`$ at $`y_j`$.

By (2.3) the terms with small phases sum to $`\hat f'+o(1)`$, uniformly on $`[0,\tau_*]`$. Each other term has the form $`\phi(\sigma)e^{i\lambda\sigma}`$ with $`\phi`$ fixed and smooth and $`|\lambda|\ge Q^2/(2A\delta)\to\infty`$. One integration by parts bounds its integral by $`C/|\lambda|\to0`$. The number of terms does not depend on $`k`$. This proves (3.4).

**Step 5 (comparison).** The data give $`f(0)-\hat f(0)=O(A^2Q^{-2})`$ in $`\ell^1`$, by the definition of $`g^+`$. Let $`M=1+\sup_{[0,\tau_*]}\|\hat f\|_{\ell^1}`$. As long as $`\|f\|_{\ell^1}\le M`$ on $`[0,\tau]`$, integrate $`f'=\mathsf B(\tau,f)+\mathsf R`$ and subtract $`\hat f`$:

(3.5) $`\quad f(\tau)-\hat f(\tau)=\big[f(0)-\hat f(0)\big]+\int_0^\tau\big[\mathsf B(\sigma,f)-\mathsf B(\sigma,\hat f)\big]d\sigma+\int_0^\tau\big[\mathsf B(\sigma,\hat f)-\hat f'\big]d\sigma+\int_0^\tau\mathsf R\,d\sigma.`$

The first bracket is $`O(A^2Q^{-2})`$. The second integral is $`o(1)`$ by (3.4). The third is at most $`C_M\tau_*\delta/A`$. By the Lipschitz bound of Step 3 the first integral is at most $`2CM\int_0^\tau\|f-\hat f\|_{\ell^1}d\sigma`$. So Gronwall's inequality gives $`\|f-\hat f\|_{\ell^1}\le e^{2CM\tau_*}o(1)`$. For large $`k`$ this is below $`1/2`$, so $`\|f\|_{\ell^1}\le M-\frac12`$ on the interval considered. By continuity the bound $`M`$ is never reached on $`[0,\tau_*]`$, so $`\ell^1`$ boundedness and existence hold up to $`\tau_*`$. Finally $`|u_{m+Lx}|=|g_{Lx}|=\delta(|f_{Lx}|+O(A^2Q^{-2}))`$. $`\square`$

**List of the errors.** For the reader who wants to check Proposition 4, these are all quantities that must tend to zero, on the slow time scale $`\tau=2A\delta t`$, and the hypothesis that is used.

| Source | Size in the $`\tau`$ equation or in the phase | Used |
|---|---|---|
| cubic terms, change of $`\rho`$, phase correction $`r(g)`$ | $`C_M\delta/A=C_M\delta_0Q^{-s}/A`$ | (H1) |
| coefficients $`c_l`$ on $`L\mathbb Z^2`$ | $`A^2Q^{-2}`$ | $`A`$ bounded |
| nonresonant quadratic terms | $`CA\delta Q^{-2}`$ | (3.1), $`G`$ integer, $`h^2\varepsilon`$ bounded |
| shift $`\nu_l-E_l`$ in resonant phases | $`\frac{3A^4}{Q^2}\cdot\frac{\tau_*Q^s}{2A\delta_0}=\frac{3\tau_*}{2\delta_0}A^3Q^{s-2}`$ | (H1) |
| potential on the high modes in resonant phases | $`\frac{3\tau_*Q^s}{2A\delta_0}\max_{x\in G\setminus\{0\}}\lvert W_{m+Lx}\rvert`$ | (H3) |
| $`A^2-2\langle c,d\rangle_\omega-W_m`$ in resonant phases | exactly zero, for all $`j`$ | definition of $`A`$, (1.1) |

The potential at all other modes enters only through (H4) and through bounded shifts of nonresonant phases.

## 4. Growth, given the hypotheses

**Proposition 5.** Let $`s\gt 1`$, $`\mu,K\gt 0`$ and let $`J\ge4`$ satisfy $`\frac{\mu^2}{8}(6\omega)^{-2s}\big(\frac{3}{440}\big)^sJ^{s-1}\gt K^2`$. Let $`G`$ be the integer chain set of Section 1 for this $`J`$ (either sign $`\varsigma`$), with denominator $`D`$. Define $`\delta_0`$ by $`\delta_0^2(3\omega D)^{2s}11^sJ=\mu^2/4`$. If a sequence satisfies the hypotheses of Section 3 and $`A(1+|m|^2)^{s/2}\le\mu/2`$ for all large $`k`$, then for large $`k`$ the solution of Proposition 4 with $`\tau_*=t_*`$ from Lemma 3 satisfies $`\|u(0)\|_{H^s}\le\mu`$ and $`\|u(T)\|_{H^s}\ge K`$ with $`T=t_*/(2A\delta)`$.

*Proof.* Points of $`G`$ are $`x=D\hat x`$ with $`\hat x`$ as in (1.2). For large $`k`$, $`1\le p/q\le2\omega`$, so $`Q|x|\le|Lx|\le2\omega Q|x|`$. By (H2), $`1+|m+Lx|^2\le(3\omega Q|x|)^2`$ and $`|m+Lx|\ge Q|x|/2`$ for $`x\in G\setminus\{0\}`$. At time 0 only $`z_1,z_2`$ and the $`y_j`$ are occupied, and $`\sum_x|\hat f_x(0)|^2=J-\frac12\leq J`$. So

$`\|u(0)\|_{H^s}^2\le\frac{\mu^2}4+\delta_0^2Q^{-2s}\sum_x|\hat f_x(0)|^2(3\omega QD|\hat x|)^{2s}\le\frac{\mu^2}4+\delta_0^2(3\omega D)^{2s}11^sJ=\frac{\mu^2}2.`$

At time $`T`$, Proposition 4, (1.2) and Lemma 3 give

$`\|u(T)\|_{H^s}^2\ge\delta_0^2(D/2)^{2s}\Big(\sum_jZ_j(t_*)^2(3j)^s-o(1)\Big)\ge\frac12\delta_0^2(D/2)^{2s}\Big(\frac{3J}{40}\Big)^s=\frac{\mu^2}{8}(6\omega)^{-2s}\Big(\frac3{440}\Big)^sJ^{s-1}\gt K^2.\ \square`$

**Remark (time).** The time $`T=t_*/(2A\delta)`$ is finite, but we give no bound for it in terms of $`\mu`$ and $`K`$. The construction as written does not give a useful one. The common denominator $`D`$ comes from a rational approximation of a chain, and it is very large (more than a hundred digits in exact examples with $`J=7`$, see the output of the checker). Also $`\delta_0`$, $`Q`$ and $`A`$ depend on $`D`$, on the speed at which $`|n|^s|W_n|`$ or the tail of $`W`$ tends to zero, and on the approximants of $`\omega`$.

## 5. Proof of Theorem 2

Let $`\mu,K\gt 0`$. Fix $`J`$, $`D`$, $`\kappa_0=2D^2`$ and $`\delta_0`$ by Proposition 5. Note $`\varepsilon=q^2(\omega-p/q)(\omega+p/q)\ne0`$ by irrationality, and $`|\varepsilon|\le(2\omega+1)q^2|\omega-p/q|`$ when $`|\omega-p/q|\le1`$. It remains to choose the sequences. By passing to a subsequence we may assume that $`\varepsilon`$ has a constant sign.

**Case (a): $`1\lt s\le2`$.** Take $`p/q`$ with $`q\to\infty`$ and $`\varepsilon\to0`$. Since $`W\in H^s`$, $`|n|^s|W_n|\to0`$. Fix one $`m`$ so large that (H4) holds for all $`k`$ (Remark in Section 3). Let $`w=W_m`$. We choose $`\varsigma`$ and $`h`$ such that $`A^2=2\varsigma\kappa_0h^2\varepsilon+w`$ is small and positive.

Let $`\eta\in(0,1)`$, with $`\eta^2\lt |w|/2`$ if $`w\neq0`$. We need $`h\ge1`$ with $`A^2\in[\eta^2,2\eta^2]`$. If $`w\le0`$, choose $`\varsigma\varepsilon\gt 0`$. We then need $`2\kappa_0|\varepsilon|h^2\in[|w|+\eta^2,|w|+2\eta^2]`$. If $`w\gt 0`$, choose $`\varsigma\varepsilon\lt 0`$. We then need $`2\kappa_0|\varepsilon|h^2\in[w-2\eta^2,w-\eta^2]`$. This interval is contained in $`(0,\infty)`$. In both cases the interval is fixed, lies in $`(0,\infty)`$ and has length $`\eta^2`$. The numbers $`2\kappa_0|\varepsilon|h^2`$, $`h=1,2,\dots`$, start at $`2\kappa_0|\varepsilon|\to0`$, and their gaps up to a fixed level tend to 0 as $`\varepsilon\to0`$. So a suitable $`h`$ exists for all $`k\ge k(\eta)`$. Also $`h^2|\varepsilon|`$ is bounded and $`Q\ge q\to\infty`$.

Now let $`\eta=\eta_i\to0`$ and choose for each $`i`$ an index $`k_i\ge k(\eta_i)`$, increasing in $`i`$, so large that $`Q^{-s}\le\eta_i^2`$ and $`\max_{x\in G\setminus\{0\}}|W_{m+Lx}|\le\eta_i^2Q^{-s}`$ for every admissible choice of $`h`$. The last condition is possible because $`|m+Lx|\ge Q|x|-|m|\ge Q/2`$ and $`|n|^s|W_n|\to0`$. Along this sequence $`A\in[\eta_i,2\eta_i]`$. (H1) holds because $`s\le2`$ gives $`A^3Q^{s-2}\le A^3\to0`$, and $`Q^{-s}/A\le\eta_i`$. (H2) holds because $`m`$ is fixed. (H3) holds because $`\eta_i^2Q^{-s}\le\eta_iAQ^{-s}`$. Since $`m`$ is fixed and $`A\to0`$, $`A(1+|m|^2)^{s/2}\le\mu/2`$ for large $`i`$. Proposition 5 gives the claim.

**Case (b): $`s\gt 2`$.** Since $`s\gt 2`$, $`\frac{s-2}3\lt s-1`$. Fix $`\theta`$ with $`\frac{s-2}3\lt \theta\lt \min(\tau/2,\,s-1)`$. Take $`p/q`$ with $`q\to\infty`$ and $`|\omega-p/q|\le q^{-2-\tau}`$, so $`0\lt |\varepsilon|\le(2\omega+1)q^{-\tau}`$. Choose $`\varsigma`$ with $`\varsigma\varepsilon\gt 0`$, so $`B=2\kappa_0h^2|\varepsilon|`$. Let $`h\ge1`$ be the least integer with

$`2\kappa_0h^2|\varepsilon|\ge4(hq)^{-2\theta}.`$

It exists, since the left side increases to infinity in $`h`$ and the right side decreases. Since $`\tau\gt 2\theta`$, $`h=1`$ fails for large $`k`$. So $`h\ge2`$, the inequality fails for $`h-1\ge h/2`$, and

$`4Q^{-2\theta}\le B\le\Big(\frac h{h-1}\Big)^{2+2\theta}4Q^{-2\theta}\le C_1Q^{-2\theta},\qquad C_1=4^{2+\theta}.`$

*Choice of $`m`$.* Let $`c_1\in(0,1)`$ and $`\varrho=c_1Q^{\theta/s}`$. The annulus $`\{\varrho/2\le|n|\le\varrho\}`$ contains at least $`c_2\varrho^2`$ lattice points for large $`k`$, with an absolute $`c_2\gt 0`$. Since $`W\in H^{2s-1}`$,

$`\sum_{\varrho/2\le|n|\le\varrho}|W_n|^2\le(\varrho/2)^{-2(2s-1)}o(1).`$

So some $`m`$ in the annulus has $`|W_m|=o(\varrho^{-2s})=o(Q^{-2\theta})`$. For large $`k`$, $`|W_m|\le Q^{-2\theta}`$ and

$`3Q^{-2\theta}\le A^2=B+W_m\le(C_1+1)Q^{-2\theta}.`$

For large $`k`$, $`A(1+|m|^2)^{s/2}\le(C_1+1)^{1/2}Q^{-\theta}(2c_1^2Q^{2\theta/s})^{s/2}=(C_1+1)^{1/2}2^{s/2}c_1^s`$. Fix $`c_1`$ so small that this is at most $`\mu/2`$.

*Hypotheses.* $`h^2|\varepsilon|\to0`$. (H1): $`A\to0`$, $`A^3Q^{s-2}=O(Q^{s-2-3\theta})\to0`$, and $`Q^{-s}/A=O(Q^{\theta-s})\to0`$ since $`\theta\lt s-1`$. (H2): $`|m|\le Q^{\theta/s}`$ and $`\theta\lt s`$. (H3): $`|W_n|\le C|n|^{1-2s}`$ and $`|m+Lx|\ge Q/2`$, so the maximum is $`O(Q^{1-2s})`$. This is $`o(AQ^{-s})`$, because $`AQ^{-s}\ge Q^{-\theta-s}`$ and $`\theta\lt s-1`$. (H4): $`|m|\to\infty`$. Proposition 5 gives the claim. $`\square`$

## 6. Proof of Theorem 3 (square torus)

**Known results used** (Colliander, Keel, Staffilani, Takaoka, Tao, arXiv 0808.1742, Section 2.2, Propositions 2.1 and 2.2, Theorem 3.1 and Section 4). For all large $`N`$ there is a finite set $`\Lambda=\Lambda_1\cup\dots\cup\Lambda_N\subset\mathbb Z^2\setminus\{0\}`$ (disjoint generations) with these properties.

- Closure: if three points of $`\Lambda`$ form a right triangle, the fourth vertex of the rectangle is in $`\Lambda`$.
- Every $`n\in\Lambda_j`$ with $`j\lt N`$ is a parent in exactly one nuclear family, and every $`n\in\Lambda_{j+1}`$ is a child in exactly one. A nuclear family is a rectangle with two opposite vertices in $`\Lambda_j`$ (parents) and two in $`\Lambda_{j+1}`$ (children). There are no other rectangles in $`\Lambda`$.
- With $`S_j=\sum_{n\in\Lambda_j}|n|^{2s}`$, $`S_{N-2}\ge\frac12\,2^{(s-1)(N-5)}S_3`$.

For every $`\epsilon\gt 0`$ and $`N\ge6`$ the toy model $`-i\dot b_j=-|b_j|^2b_j+2b_{j-1}^2\bar b_j+2b_{j+1}^2\bar b_j`$ (with $`b_0=b_{N+1}=0`$) has a solution and a time $`\tau_0`$ with $`\sum|b_j|^2=1`$, $`|b_j(0)|\le\epsilon`$ for $`j\ne3`$ and $`|b_{N-2}(\tau_0)|\ge1-\epsilon`$.

**Lemma 6 (averaging over translates).** Let $`\Lambda\subset\mathbb Z^2\setminus\{0\}`$ be finite, $`\sigma\ge0`$ and $`W\in H^\sigma`$. Then there are $`m=m(q)`$ with $`|m|\le q/4`$ and $`\max_{x\in\Lambda}|W_{m+qx}|=o(q^{-1-\sigma})`$ as $`q\to\infty`$.

*Proof.* If $`|m|\le q/4`$ and $`x\in\Lambda`$, then $`|m+qx|\ge q/2`$. So $`\sum_{|m|\le q/4}\sum_{x\in\Lambda}|W_{m+qx}|^2\le|\Lambda|\sum_{|n|\ge q/2}|W_n|^2\le|\Lambda|(q/2)^{-2\sigma}o(1)`$. The number of $`m`$ is at least $`c\,q^2`$ for large $`q`$. So some $`m`$ has $`\sum_{x\in\Lambda}|W_{m+qx}|^2=o(q^{-2-2\sigma})`$. $`\square`$

*Proof of Theorem 3.* Let $`\mu,K\gt 0`$. Choose $`N\ge6`$ with $`\frac{\mu^2}{32}16^{-s}2^{(s-1)(N-5)}\gt K^2`$ and then $`\Lambda`$. Choose $`\epsilon\in(0,1/4)`$ with $`\epsilon^2\sum_jS_j\le S_3`$, and then $`b`$ and $`\tau_0`$. Define $`\delta_0`$ by $`2\cdot4^s\delta_0^2S_3=\mu^2`$. Put $`r_x(\tau)=\delta_0b_j(\delta_0^2\tau)`$ for $`x\in\Lambda_j`$ and $`\tau_*=\tau_0/\delta_0^2`$. All these objects are now fixed. By the properties of $`\Lambda`$,

(6.1) $`\quad -ir_x'=-|r_x|^2r_x+\sum r_{x_1}\bar r_{x_2}r_{x_3}\quad(x\in\Lambda),`$

where the sum runs over $`x_1,x_2,x_3\in\Lambda`$ with $`x_1-x_2+x_3=x`$, $`x_1\ne x_2\ne x_3`$ and $`(x_1-x_2)\cdot(x_3-x_2)=0`$.

Let $`q\to\infty`$, let $`m`$ be given by Lemma 6 with $`\sigma=2s-1`$, and put $`n(x)=m+qx`$. Then

(6.2) $`\quad \max_{x\in\Lambda}|W_{n(x)}|=o(q^{-2s}).`$

Let $`u(0)`$ have the coefficients $`q^{-s}r_x(0)`$ at $`n(x)`$, $`x\in\Lambda`$, and zero otherwise. Let $`M=\sum|u_n|^2`$ and $`u_n=q^{-s}e^{i(\omega_n+2M)t}v_n(\tau)`$ with $`\tau=q^{-2s}t`$. The terms of (0.1) with $`n_2=n_1`$ or $`n_2=n_3`$ sum to $`2Mu_n-|u_n|^2u_n`$. Hence

(6.3) $`\quad -iv_n'=-|v_n|^2v_n+\sum_{n_1-n_2+n_3=n,\ n_1\ne n_2\ne n_3}v_{n_1}\bar v_{n_2}v_{n_3}e^{i\Omega q^{2s}\tau},\quad \Omega=\omega_{n_1}-\omega_{n_2}+\omega_{n_3}-\omega_n.`$

Let $`\hat v_{n(x)}=r_x`$ for $`x\in\Lambda`$ and $`\hat v_n=0`$ otherwise. We insert $`\hat v`$ into the right side of (6.3). For $`n_i=n(x_i)`$ with $`x_i\in\Lambda`$ we have $`n=n(x_1-x_2+x_3)`$ and

$`\Omega=-2q^2(x_1-x_2)\cdot(x_3-x_2)+W_{n_1}-W_{n_2}+W_{n_3}-W_n.`$

- If the scalar product is not zero, then $`|\Omega|\ge2q^2-4\sup|W|\geq1`$ for large $`q`$. The phase speed in $`\tau`$ is at least $`q^{2s}`$, and an integration by parts bounds the integral of this term over $`[0,\tau]`$ by $`Cq^{-2s}`$.
- If it is zero, then $`x_1-x_2+x_3\in\Lambda`$ by closure. By (6.2) the phase $`\Omega q^{2s}\tau`$ is $`o(1)`$ uniformly for $`\tau\le\tau_*`$. By (6.1) these terms and $`-|\hat v_n|^2\hat v_n`$ sum to $`-i\hat v'+o(1)`$.

There are finitely many terms. So $`\hat v`$ solves (6.3) up to an error whose time integral is $`o(1)`$ in $`\ell^1`$, uniformly on $`[0,\tau_*]`$. The right side of (6.3) is cubic and locally Lipschitz in $`\ell^1`$ with constants that do not depend on $`q`$. As in Step 5 of Section 3, Gronwall's inequality and continuity give existence on $`[0,\tau_*]`$ and $`\sup_{\tau\le\tau_*}\|v-\hat v\|_{\ell^1}\to0`$.

For $`x\in\Lambda`$, $`|m|\le q/4`$ gives $`q|x|/2\le|n(x)|`$ and $`1+|n(x)|^2\le(2q|x|)^2`$. So

$`\|u(0)\|_{H^s}^2\le4^s\delta_0^2\sum_j|b_j(0)|^2S_j\le4^s\delta_0^2(S_3+\epsilon^2\sum_jS_j)\le2\cdot4^s\delta_0^2S_3=\mu^2,`$

$`\|u(q^{2s}\tau_*)\|_{H^s}^2\ge4^{-s}\big(\delta_0^2(1-\epsilon)^2S_{N-2}-o(1)\big)\ge\tfrac14 4^{-s}\delta_0^2S_{N-2}\ge\tfrac{\mu^2}{16}16^{-s}2^{(s-1)(N-5)}\gt K^2.`$

In the last line we used $`(1-\epsilon)^2\ge9/16`$, $`S_{N-2}\ge\frac12 2^{(s-1)(N-5)}S_3`$ and $`\delta_0^2S_3=\mu^2/(2\cdot4^s)`$. $`\square`$

## 7. Comparison with earlier results

- **Giuliani, arXiv 2308.13468, Theorem 1.3.** It proves strong instability for $`W\in H^{s_0}`$, $`s_0\gt 2s`$. The paper says: "It is not clear whether the regularity required in Theorem 1.3 on the convolution potential is optimal or not." Theorem 1 lowers the requirement by one derivative and includes the endpoint $`\sigma=2s-1`$. For $`1\lt s\le2`$ and irrational tori Theorem 2(a) lowers it to $`\sigma=s`$.
- **The set of tori.** The question allows $`|\omega-p/q|\le cq^{-2-2s}`$ with some constant $`c`$. The proof of Theorem 2.2 of Giuliani and Guardia (arXiv 2110.15845) fixes $`\tau\gt 2s`$, and their definition of the set, in Section 2.1 after (2.8), asks that $`\omega`$ is "$`(\tau',\mathtt c)`$-approximable" for "some $`\tau'\gt \tau`$", so for $`\tau=2s`$ the exponent is strictly larger than $`2s`$. (Definition 1.5 of arXiv 2308.13468 is written without the strict inequality.) If $`q^{2+2s}|\omega-p/q|`$ stays bounded below, the detuning times the length of the time interval does not tend to zero in that approach, even for $`W=0`$. Theorem 2 covers these tori too.
- **Potential zero.** For $`W=0`$ and small $`H^s`$ data, $`s\gt 1`$, the closest result on irrational tori that we found is Theorem 2.2 of arXiv 2110.15845, on a set of $`\omega`$ of Hausdorff dimension $`(1+s)^{-1}`$. For almost every $`\omega`$ their Theorem 2.1 gives growth by any factor with small $`L^2`$ norm and no smallness in $`H^s`$. Theorem 2(a) gives small $`H^s`$ data for almost every $`\omega`$ when $`1\lt s\le2`$, and (b) asks for the exponent $`2+\tau`$ with $`\tau\gt 2(s-2)/3`$ in place of $`\tau\gt 2s`$.
- **Square torus.** Guardia, arXiv 1211.1267, Theorem 1.5, states strong instability for every $`s_0\gt 0`$ when $`\omega=1`$. Remark 3 of arXiv 2308.13468 quotes the same theorem with the requirement $`s_0\gt (70/17)s`$. We compared with the arXiv text only. The journal version (Comm. Math. Phys. 329 (2014), 405-434, DOI 10.1007/s00220-014-1977-1) could not be opened. The publisher page and the author copy were both unavailable on several attempts. So we do not know which threshold it states or proves. In the arXiv text, Lemma 5.1 is checked for the scaling parameter $`\lambda=e^{\kappa\gamma N}`$ of Theorem 1.4. The proof of Theorem 1.5 uses a larger $`\lambda`$ and says that the validity "can be easily seen". Small data in $`H^s`$ force $`\lambda^2\gtrsim\mu^{-2}\min_\Lambda|n|^{2s}`$, and then the detuning estimate in Lemma 5.1 seems to need $`s_0\ge2s`$ up to lower order factors. So we do not see how that text proves the range below $`2s`$. This is a remark on the proof and not a claim that the statement is false. Theorem 3 gives a complete proof for $`\sigma\ge2s-1`$. If the statement of 2012 is correct as printed, Theorem 3 is contained in it. Theorem 2, which is the main new content, does not use Theorem 3 or any statement on the square torus, and is not affected.
- **Translation of the resonant set.** Bambusi, Guardia and Langella, arXiv 2612.26677, Section 4.1, translate and dilate the resonant set to avoid modes where a smooth multiplicative potential acts badly. Lemma 6 also uses translates. The averaging against $`|W_n|^2`$ and the resulting threshold are not there.
- **Transfer assisted by a background.** The idea of letting a background harmonic complete a pair of orthogonal high frequencies to a resonant quartet is in Chen, arXiv 2611.24906 (Section 1.1), for the square torus and $`W=0`$. There the background is a one-dimensional solution whose temporal frequency is matched to an integer, the frequencies form a binary tree, and the result is a single small datum with $`\|u(t)\|_{H^s}\to\infty`$. On the square torus the values $`2\langle c,d\rangle`$ are even integers, so a single small Fourier mode cannot be tuned in this way. The new parts here are the irrational tori, where the small number $`2\langle c,d\rangle_\omega`$ lets one Fourier mode do this for all triangles at once, the potential $`W`$, the chain with one common product (Section 1), and the cascade with the identity (2.2) (Section 2). We do not obtain infinite growth of one solution.
- **Plane waves.** Corollary 6.2 of arXiv 2611.24906 gives growth near every plane wave on the square torus for $`s\ge2`$ and $`W=0`$. Here the background is part of the small solution and its amplitude is tuned to the torus. We do not claim instability of a fixed plane wave.
- **Stability results on irrational tori.** Staffilani and Wilson, arXiv 1806.01635, show that energy transfer is harder to detect on irrational tori. There is no conflict. Theorem 2 gives finite growth, and the time is of order $`1/(A\delta)`$, which grows with the frequencies used.

## 8. What stays open

- Optimality. We do not show that the property fails for any $`W`$ below these classes.
- The square torus for $`\sigma\lt 2s-1`$ (see the remark on arXiv 1211.1267).
- Badly approximable $`\omega`$, and for $`s\gt 2`$ the irrational $`\omega`$ that are not in (b).
- For $`s\gt 2`$ on irrational tori, potentials rougher than $`H^{2s-1}`$. The exponent is not optimized there.
