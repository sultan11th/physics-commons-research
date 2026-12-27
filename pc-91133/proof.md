# Opposite coupling signs do not improve the leading squeezing constant at degree $`N^{2/3}`$

## 0. Statement

Let $`m\ge 2`$, $`N=m^3`$, $`d=m^2`$, so $`d^{3/2}=N`$ and $`d^3=N^2`$. Let $`\theta`$ be a real symmetric $`N\times N`$ matrix with zero diagonal, $`|\theta_{ij}|\lt \pi/2`$, and at most $`d`$ nonzero entries in each row. The state, the squared Wineland parameter $`\xi^2`$ and its infimum $`S_m`$ over all such $`\theta`$ are as in the problem. For $`r=0,1`$ put

```math
F_r(u)=\frac{e^u(e^u-u+ru^3/6)}{u},\qquad C_r=\min_{u\gt 0}F_r(u).
```

**Theorem.** $`\lim_{m\to\infty} m^2S_m=C_1=3.8130396854\ldots`$. In particular $`\liminf_{m\to\infty}m^2S_m=C_1`$, so the answer to the question is yes. The lower bound is uniform in the graph and in the signed angles, including angles that approach $`\pm\pi/2`$.

**What was known.** The note that poses the question (DelicateNorman, *signed-ising-squeezing*, commit 082d3e0, below "the note") proves the limit $`C_1`$ for nonnegative angles, and $`C_0\le\liminf\le\limsup\le C_1`$ for arbitrary signs. Sections 1, 2 and 8 below follow that note and are written out for completeness. New are Sections 3 to 7, that is, the lower bound $`C_1`$ for arbitrary signs. The idea of using rank and trace against a coherent sum is the one behind the Welch bounds (Datta, Howard and Cochran, arXiv 0909.0206, Theorem 2.3).

**Conventions.** $`C`$ denotes a constant that depends only on the number $`K`$ of Section 2 (and on a fixed order $`k`$ where one is present). It may change from line to line. All statements are for $`d`$ large enough. $`\mathrm{mean}_i`$ is the average over $`i=1,\dots,N`$. Norms of matrices and tensors are Euclidean (Frobenius) norms, and $`\|\cdot\|_{op}`$ is the operator norm.

## 1. The exact noise

Put $`t_{ij}=\tan\theta_{ij}`$, $`p_i=\prod_j\cos\theta_{ij}\in(0,1]`$, $`t_{iS}=\prod_{j\in S}t_{ij}`$, and

```math
M=\mathrm{mean}_i\,p_i,\qquad q=\mathrm{mean}_i\,p_i^2,\qquad c=\mathrm{mean}_i\,p_i\sum_jt_{ij}.
```

Let $`|\emptyset\rangle`$ be the input and $`|S\rangle=\prod_{j\in S}Z_j|\emptyset\rangle`$. These vectors are orthonormal. With $`L_i=\sum_j\theta_{ij}Z_j`$ one has $`U^\dagger Y_iU=Y_i\cos L_i+X_i\sin L_i`$ and $`U^\dagger X_iU=X_i\cos L_i-Y_i\sin L_i`$. Since $`e^{\mathrm iL_i}|\emptyset\rangle=p_i\sum_S\mathrm i^{|S|}t_{iS}|S\rangle`$ and $`Y_i|S\rangle=-\mathrm i|S\cup\{i\}\rangle`$, $`X_i|S\rangle=|S\rangle`$ for $`i\notin S`$,

```math
U^\dagger Y_iU|\emptyset\rangle=-\mathrm i\,p_i\sum_{|S|\,even}(-1)^{|S|/2}t_{iS}|S\cup\{i\}\rangle+p_i\sum_{|S|\,odd}(-1)^{(|S|-1)/2}t_{iS}|S\rangle .
```

Only sets $`S`$ of neighbours of $`i`$ contribute, because $`t_{ii}=0`$. Moreover $`Z_i|\emptyset\rangle=|\{i\}\rangle`$ and $`\langle X_i\rangle=p_i`$. The means of $`Y_\Sigma`$ and $`Z_\Sigma`$ vanish. The symmetrized covariance of $`(Y_\Sigma,Z_\Sigma)`$ divided by $`N`$ is the real part of the Gram matrix. It equals

```math
\begin{pmatrix}v+c^2&c\\c&1\end{pmatrix},\qquad \xi^2=\lambda_{\min}/M^2 ,
```

where $`v`$ is its determinant. Let $`V_k`$ be $`1/N`$ times the squared norm of the sum over $`i`$ of the terms with $`|S|=k`$. A term of even order and a term of odd order can have the same label, but then one amplitude is imaginary and the other real. Terms of different orders of equal parity have labels of different size. So all orders are orthogonal in the real inner product, and $`V_0=q`$. Hence

```math
v=q+(V_1-c^2)+\sum_{k\ge2}V_k,\qquad V_1=\mathrm{mean}_j\,s_j^2,\quad s_j=\sum_ip_it_{ij},\quad \mathrm{mean}_j\,s_j=c. \tag{1.1}
```

Since $`V_1-c^2\ge0`$, every term in this sum is nonnegative. For odd $`k`$ the amplitudes of the label $`S`$ from different $`i`$ carry the same sign factor. So

```math
V_3=\frac1N\sum_{|S|=3}\Big(\sum_ip_it_{iS}\Big)^2. \tag{1.2}
```

At order $`k`$ there are at most $`N\binom dk`$ pairs $`(i,S)`$ and so at most that many labels. By Cauchy-Schwarz over the labels,

```math
V_k\ge\frac{(\mathrm{mean}_i\,p_ie_k(t_i))^2}{\binom dk}, \tag{1.3}
```

where $`e_k(t_i)`$ is the elementary symmetric polynomial of row $`i`$.

**Probabilities.** For fixed $`i`$ let $`s_{ij}=\sin\theta_{ij}`$. Then $`p_i^2t_{iS}^2=\prod_{j\in S}s_{ij}^2\prod_{j\notin S}(1-s_{ij}^2)`$ is the probability that a sum of independent Bernoulli variables with success probabilities $`s_{ij}^2`$ succeeds exactly on $`S`$. In particular $`\sum_Sp_i^2t_{iS}^2=1`$, and $`p_i|t_{iS}|\le1`$.

## 2. Reductions

It is enough to prove $`\liminf d\,\xi^2\ge C_1`$ for every sequence $`m\to\infty`$ of admissible matrices with $`d\,\xi^2\le K:=4`$. (If $`\liminf m^2S_m\lt C_1\lt 4`$, choose near-minimizers along a subsequence. They violate this.)

**Lemma 1.** For such a sequence $`v\le C`$, $`C^{-1}\sqrt d\le|c|\le\sqrt d`$ and $`M\ge C^{-1}`$.

*Proof.* By Cauchy-Schwarz and $`p_i^2\sum_jt_{ij}^2\le1`$ we have $`|c|\le\sqrt d`$. The larger eigenvalue is at most the trace $`1+v+c^2`$, so $`\lambda_{\min}\ge v/(1+v+c^2)`$ and

```math
v\le\frac{KM^2}{d}(1+v+c^2). \tag{2.1}
```

With $`M\le1`$ and $`c^2\le d`$ this gives $`v(1-K/d)\le K(1+d)/d`$, so $`v\le C`$. Also $`v\ge q\ge M^2`$ by (1.1), so (2.1) gives $`c^2\ge d/K-1-v\ge d/(2K)`$ for large $`d`$. The lower bound for $`M`$ is proved after (2.6). $`\square`$

Reversing the sign of $`\theta`$ reverses the sign of $`c`$ and changes neither $`M`$, $`q`$, $`v`$ nor any $`V_k`$. So we assume $`c\gt 0`$.

**Small, large and giant entries.** Put $`\varepsilon=d^{-5/12}`$ and $`\ell=\log^2d`$. Write each row as $`t_i=l_i+g_i`$, where $`l_i`$ keeps the entries with $`|t_{ij}|\le\varepsilon`$ (small) and $`g_i`$ those with $`|t_{ij}|\gt \varepsilon`$ (large). An entry with $`|t_{ij}|\gt 1`$ is called giant. $`\tau_i`$ keeps all entries with $`|t_{ij}|\le1`$. All these conditions are symmetric in $`i,j`$. Put

```math
R_i=\sum_jl_{ij}^2,\quad r_i=\sum_j\tau_{ij}^2,\quad h_i=\#\{j:|t_{ij}|\gt 1\},\quad x_i=d^{-1/2}\sum_jl_{ij},
```

```math
a_i=\prod_{j\,small}\cos\theta_{ij},\quad \kappa_i=\prod_{j\,large}\cos\theta_{ij},\quad p_i=a_i\kappa_i .
```

Then $`x_i^2\le R_i\le r_i`$. With $`\alpha=\varepsilon^{-2}\log(1+\varepsilon^2)\to1`$, and because $`\log(1+s)/s`$ decreases,

```math
a_i\le e^{-\alpha R_i/2}. \tag{2.2}
```

Since $`1+s\ge2^s`$ on $`[0,1]`$ and $`1+s\ge2`$ for $`s\ge1`$, we have $`p_i\le2^{-(r_i+h_i)/2}`$. If $`J`$ is a set of at most three giant positions of row $`i`$ then, because $`|t_{ij}|\cos\theta_{ij}\le1`$,

```math
p_i\prod_{j\in J}|t_{ij}|\le2^{3/2}\,2^{-(r_i+h_i)/2}. \tag{2.3}
```

So the left side of (2.3) times any fixed polynomial in $`r_i,h_i`$ is at most $`C`$. We also use

```math
\kappa_i\|g_i\|\le1,\qquad |t_{ij}|\,p_j\le1 . \tag{2.4}
```

The first follows from $`\kappa_i^2(1+\|g_i\|^2)\le1`$. The second holds because $`p_j\le\cos\theta_{ij}`$.

**Lemma 2 (large entries).** For fixed $`k\ge1`$ and every $`i`$,

```math
\sum_{j\,large}|s_{ij}|\big(P^{(j)}_{k-1}\big)^{1/2}\le C_k/\varepsilon,\qquad
p_i\sum_{|S|=k,\ S\ni\text{a large position}}|t_{iS}|\le C_k\,d^{(k-1)/2}/\varepsilon .
```

Here $`P^{(j)}_{n}=(p_i^{(j)})^2e_n((t_{il}^2)_{l\ne j})`$ with $`p_i^{(j)}=\prod_{l\ne j}\cos\theta_{il}`$ is the probability of exactly $`n`$ successes among the positions $`l\ne j`$.

*Proof.* Let $`\sigma=\sum_{j\,large}s_{ij}^2`$. By Markov's inequality for $`e^{-\#}`$, $`P^{(j)}_n\le e^n\prod_{l\ne j}(1-(1-e^{-1})s_{il}^2)\le e^ne^{-(1-1/e)(\sigma-1)}`$. For large $`j`$ we have $`|s_{ij}|\ge\varepsilon/\sqrt{1+\varepsilon^2}\ge\varepsilon/2`$, so $`\sum_{j\,large}|s_{ij}|\le2\sigma/\varepsilon`$. The first bound follows since $`\sigma e^{-(1-1/e)(\sigma-1)/2}`$ is bounded. For the second, pick a large $`j\in S`$. The sum is at most $`\sum_{j\,large}|s_{ij}|\,p_i^{(j)}\sum_{|S'|=k-1,\,j\notin S'}|t_{iS'}|`$, and the inner sum with its factor is at most $`\binom{d}{k-1}^{1/2}(P^{(j)}_{k-1})^{1/2}`$ by Cauchy-Schwarz. $`\square`$

**Consequences.** For fixed $`k\ge1`$, uniformly in $`i`$,

```math
\frac{p_ie_k(t_i)}{\binom dk^{1/2}}=\frac{p_ix_i^k}{\sqrt{k!}}+o(1). \tag{2.5}
```

Indeed the sets with a large position contribute $`O(d^{-1/2}/\varepsilon)=O(d^{-1/12})`$ after division. For the others, $`|(\sum_jl_{ij})^k-k!\,e_k(l_i)|\le\binom k2R_i(dR_i)^{(k-2)/2}`$ for $`k\ge2`$, and $`p_iR_i^{k/2}\le C`$. This gives an error $`O(1/d)`$ after division. For $`k=1`$ this reads

```math
c=\sqrt d\,\mathrm{mean}_i\,p_ix_i+O(1/\varepsilon). \tag{2.6}
```

*End of the proof of Lemma 1.* By (2.6), for every $`A\gt 1`$, $`C^{-1}\le c/\sqrt d\le AM+\sup_{|x|\gt A}|x|e^{-\alpha x^2/2}+o(1)`$. Fix $`A`$ so large that the supremum is below $`C^{-1}/4`$. Then $`M\ge C^{-1}/(2A)`$ for large $`d`$. $`\square`$

**Good vertices.** Let $`\mathcal G=\{i:p_i\ge e^{-\ell/2}\}`$. If $`i\in\mathcal G`$ then $`r_i\le2\ell`$ and $`h_i\le2\ell`$. (Use $`p_i\le2^{-(r_i+h_i)/2}`$ and $`1/\log2\lt 2`$.) If $`i\notin\mathcal G`$ then $`p_i\lt e^{-\ell/2}`$, which is smaller than every fixed power of $`1/d`$. Also $`p_i\,r_i^bh_i^b\le p_i^{1/2}\cdot C_b\le C_be^{-\ell/4}`$ for $`i\notin\mathcal G`$. Let $`\pi_j=p_j`$ for $`j\in\mathcal G`$ and $`\pi_j=0`$ otherwise.

**Lemma 3 (every good row has the same weighted row sum, up to a small error).** Put $`e_i=s_i-c`$ with $`s_i=\sum_jt_{ij}p_j`$. Then $`\sum_ie_i^2\le CN`$. For $`i\in\mathcal G`$,

```math
\sum_{j}t_{ij}\pi_j=c+e_i+O(\ell),\qquad y_i:=\sum_jl_{ij}\pi_j=c+e_i+O(\ell/\varepsilon).
```

*Proof.* By the symmetry of $`T=(t_{ij})`$, $`s_i`$ is the column sum in (1.1). So $`\sum_ie_i^2=N(V_1-c^2)\le Nv`$. For $`i\in\mathcal G`$ the entries with $`j\notin\mathcal G`$ contribute at most $`d\,e^{-\ell/2}`$ (not giant) plus $`h_i\le2\ell`$ (giant, by (2.4)). This is the first claim. For the second, the giant entries contribute at most $`h_i`$, and the entries with $`\varepsilon\lt |t_{ij}|\le1`$ at most $`\sum t_{ij}^2/\varepsilon\le r_i/\varepsilon\le2\ell/\varepsilon`$. $`\square`$

Lemma 3 is the reason why signs can be handled. The first order noise $`V_1-c^2`$ is bounded, so against the test vector $`p`$ every row looks coherent. Note $`\ell/\varepsilon=\ell d^{5/12}=o(\sqrt d)`$.

## 3. A linear algebra lemma

**Lemma 4.** Let $`z`$ be a real vector, $`\kappa=\prod_k(1+z_k^2)^{-1/2}`$, and let $`\Pi`$ be a symmetric matrix with $`0\le\Pi\le1`$. Put $`\omega=\kappa\,\big|\sum_{k\ne n}z_kz_n\Pi_{kn}\big|`$. Then

```math
\omega\le\big(2\kappa^2e_2((z_k^2)_k)\big)^{1/2}\le\sqrt2\qquad\text{and}\qquad\omega\le3(1-\kappa).
```

*Proof.* Let $`O=\kappa(zz^T-\mathrm{diag}(z_k^2))`$, so $`\omega=|\mathrm{tr}(\Pi O)|`$. $`O`$ is a rank one positive matrix minus a positive matrix, so it has at most one positive eigenvalue $`\lambda`$. Its trace is zero, so its negative eigenvalues add up to $`-\lambda`$. As $`0\le\Pi\le1`$, $`\mathrm{tr}(\Pi O)\in[-\lambda,\lambda]`$. Now $`\lambda\le\|O\|=(2\kappa^2e_2(z^2))^{1/2}`$, and $`\kappa^2e_2(z^2)`$ is the probability of exactly two successes (Section 1), hence at most $`1`$. Also $`\lambda\le\kappa\|z\|^2\le\kappa(\kappa^{-2}-1)=(1-\kappa)(1+\kappa)/\kappa`$. If $`\kappa\ge1/2`$ this is at most $`3(1-\kappa)`$. If $`\kappa\lt 1/2`$ then $`\sqrt2\lt 3/2\lt 3(1-\kappa)`$. $`\square`$

## 4. Triples with a repeated leaf are negligible

Let $`A`$ be the tensor $`A_{jkn}=\sum_ip_it_{ij}t_{ik}t_{in}`$ for pairwise distinct $`j,k,n\in\{1,\dots,N\}`$, and $`A_{jkn}=0`$ otherwise. By (1.2),

```math
\|A\|^2=6NV_3\le CN. \tag{4.1}
```

Let $`W=\sum_{i\in\mathcal G}p_i\tau_i\tau_i^T`$, restricted to indices in $`\mathcal G\times\mathcal G`$, and $`Q=\|W\|^2`$. In this section $`\tau_i`$ is also restricted to $`\mathcal G`$. Then

```math
Q=\sum_{i\in\mathcal G}p_i\,\tau_i^TW\tau_i=\sum_{i,i'\in\mathcal G}p_ip_{i'}(\tau_i\cdot\tau_{i'})^2 .
```

For $`i\in\mathcal G`$ we have $`\sum_j|\tau_{ij}|\le(dr_i)^{1/2}\le(2d\ell)^{1/2}`$. The matrix $`(\tau_{ij})_{\mathcal G\times\mathcal G}`$ is symmetric, so its operator norm is at most its largest absolute row sum. Therefore

```math
\|W\|_{op}\le2d\ell,\qquad 0\le W_{jj}\le r_j\le2\ell,\qquad |W_{jk}|\le2\ell,\qquad \|We_j\|\le(\|W\|_{op}W_{jj})^{1/2}\le2\ell\sqrt d . \tag{4.2}
```

**Lemma 5.** $`Q\le C\ell N\sqrt d`$.

*Proof.* Let $`B_{jkn}=W_{jk}\pi_n`$ for pairwise distinct $`j,k,n\in\mathcal G`$ and $`0`$ otherwise. Then $`\|B\|^2\le Q\sum_n\pi_n^2\le NQ`$. By (4.1),

```math
\langle A,B\rangle\le CN\sqrt Q. \tag{4.3}
```

We compute $`\langle A,B\rangle=\sum_ip_iS_i`$. All leaf sums run over $`\mathcal G`$. Put $`z_i=\sum_nt_{in}\pi_n`$ and $`O_i=\sum_{j\ne k}t_{ij}t_{ik}W_{jk}`$. Removing $`n=j`$ and $`n=k`$ gives

```math
S_i=z_iO_i-2\sum_jt_{ij}^2\pi_j\sum_{k\ne j}t_{ik}W_{jk}. \tag{4.4}
```

*(a) The second term of (4.4).* By (4.2), $`|\sum_{k\ne j}t_{ik}W_{jk}|\le\sqrt{r_i}\,2\ell\sqrt d+2\ell+2\ell\sum_{k\ne j\,giant}|t_{ik}|`$. (The middle term removes $`k=j`$ from the sum over entries that are not giant.) By (2.4), $`t_{ij}^2\pi_j\le|t_{ij}|`$ for giant $`j`$, and otherwise $`t_{ij}^2\pi_j\le t_{ij}^2`$. Multiply by $`p_i`$, sum over $`j`$ and use (2.3). The result is at most $`C\ell\sqrt d`$ for every $`i`$.

*(b) The first term, parts with a giant index or with the diagonal of $`W`$.* We have $`|z_i|\le(dr_i)^{1/2}+h_i`$ by (2.4), and

```math
O_i=\tau_i^TW\tau_i-\sum_j\tau_{ij}^2W_{jj}+2\sum_{j\,giant}t_{ij}(W\tau_i)_j+\sum_{j\ne k\,giant}t_{ij}t_{ik}W_{jk}.
```

By (4.2) the last three terms are at most $`2\ell r_i`$, $`2\sum_{j\,giant}|t_{ij}|\sqrt{r_i}\,2\ell\sqrt d`$ and $`2\ell\sum_{j\ne k\,giant}|t_{ij}t_{ik}|`$ in absolute value. By (2.3), $`p_i|z_i|\,|O_i-\tau_i^TW\tau_i|\le C\ell d`$ for every $`i`$.

*(c) The main part for $`i\notin\mathcal G`$.* Here $`p_i|z_i|\tau_i^TW\tau_i\le p_i((dr_i)^{1/2}+h_i)r_i\,2d\ell\le1`$ for large $`d`$.

*(d) The main part for $`i\in\mathcal G`$.* By Lemma 3, $`z_i\ge c/2`$ unless $`|e_i|\gt c/4`$. The number of exceptional $`i`$ is at most $`16\sum e_i^2/c^2\le CN/d`$. By (4.2), $`\tau_i^TW\tau_i\le2d\ell\,r_i`$, and by (2.3) with $`J=\emptyset`$ the products $`p_ir_i`$, $`p_ir_i^{3/2}`$ and $`p_ih_ir_i`$ are at most $`C`$. With $`|z_i|\le(dr_i)^{1/2}+h_i`$, each exceptional $`i`$ satisfies $`p_i\tau_i^TW\tau_i\le Cd\ell`$ and $`p_i(1+|z_i|)\tau_i^TW\tau_i\le Cd^{3/2}\ell`$. As $`\tau_i^TW\tau_i\ge0`$,

```math
\sum_{i\in\mathcal G}p_iz_i\tau_i^TW\tau_i\ge\frac c2\Big(Q-C\frac Nd\,d\ell\Big)-C\frac Nd\,d^{3/2}\ell .
```

Together, $`\langle A,B\rangle\ge\frac c2Q-CN\ell d`$. With (4.3) and $`c\ge C^{-1}\sqrt d`$ we get $`Q\le C(N\sqrt Q/\sqrt d+N\ell\sqrt d)`$. So $`Q\le C(N^2/d+N\ell\sqrt d)`$, and $`N/d=\sqrt d`$. $`\square`$

**Lemma 6.** For $`j\in\mathcal G`$ and all $`k`$ let $`D_{jk}=\sum_{i\in\mathcal G}p_i\tau_{ij}l_{ik}^2`$. Then $`\|D\|^2\le C\ell N d^{-1/12}=o(N)`$.

*Proof.* With $`H_{ii'}=\sum_kl_{ik}^2l_{i'k}^2`$ (sum over all $`k`$), $`\|D\|^2=\sum_{i,i'\in\mathcal G}p_ip_{i'}(\tau_i\cdot\tau_{i'})H_{ii'}\le\sqrt Q\,\big(\sum_{i,i'\in\mathcal G}p_ip_{i'}H_{ii'}^2\big)^{1/2}`$. Here $`H_{ii'}\le\varepsilon^2R_i\le2\varepsilon^2\ell`$. By symmetry column $`k`$ of $`(l_{ik})`$ has at most $`d`$ nonzero entries, so $`\sum_{i}p_il_{ik}^2\le d\varepsilon^2`$ and

```math
\sum_{i,i'}p_ip_{i'}H_{ii'}=\sum_k\Big(\sum_{i\in\mathcal G}p_il_{ik}^2\Big)^2\le d\varepsilon^2\sum_ip_iR_i\le Cd\varepsilon^2N .
```

So $`\|D\|^2\le C(\ell N\sqrt d\cdot\ell d\varepsilon^4N)^{1/2}=C\ell Nd^{3/4}\varepsilon^2=C\ell Nd^{3/4-5/6}`$. $`\square`$

## 5. The order three bound for arbitrary signs

Put $`\mu=\mathrm{mean}_i(1-\kappa_i)`$, $`y_*=c/(M\sqrt d)`$, $`\rho=\mathrm{mean}_i\,p_iR_i/M`$ and $`\beta=3e^{-1/2}`$.

**Proposition 7.**

```math
6V_3\ \ge\ \frac{M^8y_*^6}{q^3}+\frac{\big(M^2y_*\rho-\beta\mu\big)_+^2}{q}-o(1).
```

*Proof.* We test $`A`$ against two tensors.

**First test tensor.** $`B^1_{jkn}=\pi_j\pi_k\pi_n`$ for pairwise distinct $`j,k,n`$, and $`0`$ otherwise. Then $`\|B^1\|^2\le(Nq)^3`$. We claim

```math
P_1:=\langle A,B^1\rangle=NMc^3+o(Nd^{3/2}). \tag{5.1}
```

For a fixed center $`i`$, the triples with a large position contribute at most $`Cd/\varepsilon=o(d^{3/2})`$ by Lemma 2 with $`k=3`$. The other triples give $`p_i(y_i^3+O(R_i(dR_i)^{1/2}))=p_iy_i^3+O(\sqrt d)`$. Here $`p_i|y_i|^3\le p_i(dR_i)^{3/2}\le Cd^{3/2}`$ always, and for $`i\notin\mathcal G`$ this quantity is $`o(1)`$. Let $`i\in\mathcal G`$. If $`|e_i|\le d^{1/4}`$ then $`|y_i-c|\le C\ell d^{5/12}=o(\sqrt d)`$ by Lemma 3. Since $`0\lt c\le\sqrt d`$ (Lemma 1), also $`|y_i|\le C\sqrt d`$ for these $`i`$. So $`|y_i^3-c^3|\le|y_i-c|\,(y_i^2+|y_i|c+c^2)\le C\ell d^{5/12}\cdot d=o(d^{3/2})`$. The number of $`i`$ with $`|e_i|\gt d^{1/4}`$ is at most $`CN/\sqrt d`$, and they contribute $`O(Nd)`$ to $`\sum_ip_i|y_i^3-c^3|`$. Finally $`\sum_{i\notin\mathcal G}p_i=o(1)`$. This proves (5.1).

**Second test tensor.** For $`j\in\mathcal G`$ let $`\Pi_j`$ be the orthogonal projection of $`\mathbb R^N`$ onto the span of the vectors $`l_i`$ with $`l_{ij}\ne0`$. By symmetry $`l_{ij}=l_{ji}`$, so there are at most $`d`$ such $`i`$ and $`\mathrm{rank}\,\Pi_j\le d`$. This is where the degree bound enters. Let $`B^2_{jkn}=\pi_j(\Pi_j)_{kn}`$ for pairwise distinct $`j,k,n`$, and $`0`$ otherwise. Then $`\|B^2\|^2\le\sum_j\pi_j^2\|\Pi_j\|^2\le dNq`$. We claim

```math
P_2:=\langle A,B^2\rangle\ge N\sqrt d\,\big(M^2y_*\rho-\beta\mu-o(1)\big). \tag{5.2}
```

Center $`i`$ contributes $`\sum_j\pi_jp_it_{ij}\,\Omega_{ij}`$ with $`\Omega_{ij}=\sum_{k\ne n,\ k,n\ne j}t_{ik}t_{in}(\Pi_j)_{kn}`$.

*(a) $`j`$ large.* We have $`p_i|t_{ij}|=|s_{ij}|p_i^{(j)}`$. Lemma 4 for the row $`i`$ without position $`j`$ gives $`p_i^{(j)}|\Omega_{ij}|\le(2P_2^{(j)})^{1/2}`$. By Lemma 2 (with $`k=3`$) the sum over large $`j`$ is at most $`C/\varepsilon=o(\sqrt d)`$ for every $`i`$.

*(b) $`j`$ small, exact expansion.* If $`l_{ij}\ne0`$ then $`\Pi_jl_i=l_i`$. As $`l_i`$ and $`g_i`$ have disjoint supports, $`l_i^T\Pi_jg_i=l_i\cdot g_i=0`$. So $`t_i^T\Pi_jt_i=R_i+g_i^T\Pi_jg_i`$. Removing $`k=n`$ and then $`k=j`$ or $`n=j`$,

```math
\Omega_{ij}=R_i-\sum_kl_{ik}^2(\Pi_j)_{kk}+\Big[g_i^T\Pi_jg_i-\sum_kg_{ik}^2(\Pi_j)_{kk}\Big]-2l_{ij}\big(l_{ij}+(\Pi_jg_i)_j-l_{ij}(\Pi_j)_{jj}\big). \tag{5.3}
```

We sum $`p_i\pi_jl_{ij}`$ times each of the four terms over small $`j`$ and over $`i`$.

*(b1) First term.* This is $`\sum_ip_iR_iy_i`$. The $`i\notin\mathcal G`$ contribute $`o(1)`$ each. By Lemma 3 and $`p_iR_i\le C`$,

```math
\sum_{i\in\mathcal G}p_iR_iy_i=c\sum_{i\in\mathcal G}p_iR_i+O\Big(\sum_i|e_i|\Big)+O(N\ell/\varepsilon)=cNM\rho+o(N\sqrt d).
```

Here $`\sum_i|e_i|\le(N\cdot CN)^{1/2}`$. Note $`cNM\rho=N\sqrt d\,M^2y_*\rho`$.

*(b2) Second term.* For $`i\notin\mathcal G`$ it is at most $`p_i(dR_i)^{1/2}R_i=o(1)`$. For $`i\in\mathcal G`$ replace $`l_{ij}`$ by $`\tau_{ij}`$ in the sum over $`j`$. This costs at most $`p_i(r_i/\varepsilon)R_i\le C/\varepsilon`$ for each $`i`$. What remains is at most

```math
\Big|\sum_{j\in\mathcal G}\sum_k\pi_j(\Pi_j)_{kk}D_{jk}\Big|\le\Big(\sum_{j,k}(\Pi_j)_{kk}^2\Big)^{1/2}\|D\|\le(Nd)^{1/2}\,o(\sqrt N)=o(N\sqrt d)
```

by Lemma 6, because $`\sum_k(\Pi_j)_{kk}^2\le\mathrm{tr}\,\Pi_j\le d`$.

*(b3) Third term.* By Lemma 4 for $`z=g_i`$, the bracket times $`\kappa_i`$ is at most $`3(1-\kappa_i)`$ in absolute value. So center $`i`$ contributes at most $`a_i\sum_j|l_{ij}|\,3(1-\kappa_i)\le\sqrt d\,a_i\sqrt{R_i}\,3(1-\kappa_i)`$. By (2.2), $`a_i\sqrt{R_i}\le\sup_R\sqrt R\,e^{-\alpha R/2}=(e\alpha)^{-1/2}`$. The sum over $`i`$ is at most $`N\sqrt d\,(\beta\mu+o(1))`$.

*(b4) Fourth term.* It contributes at most $`p_i\sum_jl_{ij}^2(4\varepsilon+2\|g_i\|)\le4\varepsilon p_iR_i+2a_iR_i\kappa_i\|g_i\|\le C`$ for each $`i`$, by (2.4).

This proves (5.2).

**The two tests are nearly orthogonal.** For fixed $`j`$ the full sum $`\sum_{k,n}\pi_k\pi_n(\Pi_j)_{kn}`$ is at most $`\|\pi\|^2\le N`$, the diagonal $`k=n`$ gives at most $`N`$, and the terms with $`k=j`$ or $`n=j`$ give at most $`2\|\Pi_j\pi\|+1\le CN`$. So $`|\langle B^1,B^2\rangle|\le\sum_j\pi_j^2\,CN\le CN^2`$.

**Conclusion.** Let $`\sigma_1=P_1/(Nq)^3`$ and $`\sigma_2=(P_2)_+/(dNq)`$. For $`B=\sigma_1B^1+\sigma_2B^2`$ we have $`\|A\|^2\ge2\langle A,B\rangle-\|B\|^2`$, so

```math
\|A\|^2\ge\frac{P_1^2}{(Nq)^3}+\frac{(P_2)_+^2}{dNq}-2|\sigma_1\sigma_2\langle B^1,B^2\rangle| .
```

We have $`q\ge M^2\ge C^{-1}`$ and $`|P_1|\le CNd^{3/2}=CN^2`$. Hence $`|\sigma_1|\le C/N`$. By (4.1), $`(P_2)_+\le\|A\|\,\|B^2\|\le CN\sqrt d`$, so $`\sigma_2\le C/\sqrt d`$. The last term is $`O(N/\sqrt d)`$. Divide by $`N`$ and insert (5.1) and (5.2). With $`c=M\sqrt d\,y_*`$ and $`d^3=N^2`$ the first term becomes $`M^2c^6/(N^2q^3)=M^8y_*^6/q^3`$. The second becomes $`(M^2y_*\rho-\beta\mu)_+^2/q`$. $`\square`$

## 6. Passage to the limit

Take a subsequence that realizes $`\liminf d\xi^2`$ and along which $`M\to M_0\gt 0`$, $`q\to q_0\in[M_0^2,1]`$, $`\mu\to\mu_0`$, $`y_*\to y\gt 0`$. (By Lemma 1 all these quantities stay in compact sets, and $`y\gt 0`$.) Let $`X_d`$ take the value $`x_i`$ with probability $`p_i/(NM)`$. By (2.2), $`P(|X_d|\gt s)\le M^{-1}e^{-\alpha s^2/2}`$. So after a further subsequence $`X_d\to X`$ in law and all moments converge. Put $`u=y^2`$.

* By (2.6), $`EX=y`$.
* Since $`R_i\ge x_i^2`$, $`\liminf\rho\ge E X^2\ge u`$.
* Since $`\kappa_i=p_i/a_i\ge p_ie^{\alpha R_i/2}\ge p_ie^{\alpha x_i^2/2}`$, Jensen's inequality gives $`1-\mu=\mathrm{mean}_i\kappa_i\ge M\,E e^{\alpha X_d^2/2}\ge Me^{\alpha(EX_d)^2/2}`$. In the limit

```math
M_0\,e^{u/2}\le1-\mu_0 . \tag{6.1}
```

In the same way (Fatou) $`E e^{X^2/2}\le1/M_0`$. Let $`X'`$ be an independent copy of $`X`$. As $`|XX'|\le(X^2+X'^2)/2`$, $`E e^{|XX'|}\lt \infty`$.

**Orders other than three.** By (1.3) and (2.5), $`\liminf V_k\ge M_0^2(EX^k)^2/k!`$ for each fixed $`k\ge2`$. We have $`\sum_{k\ge2,k\ne3}(EX^k)^2/k!=E\,g(XX')`$ with $`g(z)=e^z-1-z-z^3/6`$. Since $`g''(z)=e^z-z\gt 0`$, $`g`$ is convex, and $`E\,XX'=u`$. So by Jensen

```math
\liminf\sum_{k\ge2,k\ne3}V_k\ge M_0^2g(u). \tag{6.2}
```

**The objective.** By $`\lambda_{\min}\ge v/(1+v+c^2)`$ and $`c^2/d\to M_0^2u`$,

```math
\liminf d\xi^2\ge\frac{\liminf v}{M_0^4u}. \tag{6.3}
```

Put $`z=1/M_0^2`$ and $`q_0=M_0^2(1+s)`$ with $`s\ge0`$. By (1.1), (6.2) and Proposition 7,

```math
\frac{\liminf v}{M_0^2}\ge1+s+g(u)+\frac{u^3}6\Big[(1+s)^{-3}+(1+s)^{-1}(1-\eta)^2\Big],\qquad\eta=\min\Big(1,\frac{\beta\mu_0z}{u^{3/2}}\Big). \tag{6.4}
```

(In the second term of Proposition 7, $`\rho`$ may be replaced by the smaller limit value $`u`$, since $`(\cdot)_+^2`$ is nondecreasing.)

## 7. The scalar inequality

**Lemma 8.** If $`u\gt 0`$, $`s\ge0`$, $`0\le\mu_0\lt 1`$ and $`z\ge e^u(1-\mu_0)^{-2}`$, then the right side of (6.4) times $`z/u`$ is at least $`F_1(u)`$ when $`u^3\le3/2`$.

*Proof.* Let $`\Phi=e^u-u+u^3/6`$, so $`F_1(u)=e^u\Phi/u`$ and $`1+g(u)+u^3/3=\Phi`$. Since $`(1+s)^{-3}\ge1-3s`$, $`(1+s)^{-1}\ge1-s`$ and $`0\le(1-\eta)^2\le1`$, the right side of (6.4) is at least

```math
\Phi+s\Big(1-\frac{4u^3}6\Big)-\frac{u^3}6\big(1-(1-\eta)^2\big)\ge\Phi-\frac{u^3}6\min(1,2\eta).
```

Here $`u^3\le3/2`$ was used. Write $`z=e^u(1+r)`$. Then $`r\ge0`$ and $`(1-\mu_0)^2\ge1/(1+r)`$, so $`\mu_0\le1-(1+r)^{-1/2}\le r/2`$. Hence $`\frac{u^3}62\eta\le\frac{\beta u^{3/2}}6\,r(1+r)e^u`$. We must show

```math
r\Phi\ge(1+r)\min\Big(\frac{u^3}6,\ \frac{\beta u^{3/2}}6\,r(1+r)e^u\Big). \tag{7.1}
```

If $`r\ge\frac14`$, use the first entry. As $`u^3/6\le\frac14`$ and $`\Phi-u^3/6=e^u-u\ge1`$, we get $`r\Phi-(1+r)u^3/6=r(e^u-u)-u^3/6\ge\frac14-\frac14=0`$. If $`r\lt \frac14`$, use the second entry. It is enough that $`\Phi\ge\frac{25}{16}\cdot\frac{\beta}{6}\sqrt{3/2}\,e^u`$. The right side is at most $`0.581\,e^u`$. And $`\Phi\ge e^u-u\ge(1-e^{-1})e^u\ge0.632\,e^u`$, since $`ue^{-u}\le e^{-1}`$. $`\square`$

**Proof of the lower bound.** By (6.1), $`z\ge e^u(1-\mu_0)^{-2}`$.

If $`u^3\le3/2`$, then (6.3), (6.4) and Lemma 8 give $`\liminf d\xi^2\ge F_1(u)\ge C_1`$.

If $`u^3\gt 3/2`$, use (1.3) and (2.5) for $`k=3`$ too. Then $`\liminf v\ge M_0^2E[e^{XX'}-XX']\ge M_0^2(e^u-u)`$ by Jensen, and $`\liminf d\xi^2\ge e^u(e^u-u)/u=F_0(u)`$. The function $`F_0`$ increases on $`[0.6,\infty)`$, because $`u^2e^{-u}F_0'(u)=e^u(2u-1)-u^2`$ is positive at $`0.6`$ and has derivative $`e^u(2u+1)-2u\gt 0`$. So $`F_0(u)\ge F_0((3/2)^{1/3})\gt 5.4\gt C_1`$.

Hence $`\liminf_{m\to\infty}m^2S_m\ge C_1`$. $`\blacksquare`$

## 8. The upper bound (known, from the note)

**Lemma 9.** Let a $`D`$-regular simple graph on $`N`$ vertices have codegrees $`h_{ij}`$, with $`D\le d`$, $`D/d\to1`$, $`\max_{i\ne j}h_{ij}=O(m)`$ and $`N^{-2}\sum_{i\ne j}(h_{ij}/m)^3\to1`$. Let every edge have $`\tan\theta=t=\sqrt{u/d}`$ for a fixed $`u\gt 0`$. Then $`d\xi^2\to F_1(u)`$.

*Proof.* All $`p_i^2`$ equal $`P=(1+t^2)^{-D}\to e^{-u}`$. For $`i\ne j`$ the real amplitudes agree in the label on odd subsets of common neighbours. The imaginary ones agree only if $`i\sim j`$, on $`\{i,j\}`$ together with an odd common subset. With $`a_{ij}`$ the adjacency and $`\mathcal R(h)=((1+t^2)^h-(1-t^2)^h)/2`$,

```math
v+c^2=1+\frac PN\sum_{i\ne j}(1+t^2)^{a_{ij}}\mathcal R(h_{ij}),\qquad c^2=PD^2t^2. \tag{8.1}
```

Since $`\sum_{j\ne i}h_{ij}=D(D-1)`$, $`v=1-PDt^2+\frac PN\sum_{i\ne j}[(1+t^2)^{a_{ij}}\mathcal R(h_{ij})-h_{ij}t^2]`$. The factor $`(1+t^2)^{a_{ij}}`$ changes this by $`O(Dt^2\cdot mt^2)=o(1)`$. We have $`\mathcal R(h)=ht^2+\binom h3t^6+O((ht^2)^5)`$. The remainders add up to $`O(Nm^{-5})=o(1)`$, and the cubic terms tend to $`e^{-u}u^3/6`$ because $`Nm^3t^6=u^3`$. So $`v\to e^{-u}\Phi(u)`$ and $`c^2/d\to ue^{-u}`$. As $`\lambda_{\max}\ge v+c^2`$, $`\lambda_{\min}\le v/(v+c^2)`$, and $`\lambda_{\min}\ge v/(1+v+c^2)`$. So $`d\xi^2=d\lambda_{\min}/P\to F_1(u)`$. $`\square`$

**$`m`$ a power of two (explicit).** Vertices are $`(a,b,z)\in\mathbb F_m^3`$, and $`(a,b,z)\sim(a',b',z')`$ iff $`z+z'=1+ab'+ba'`$. The rule is symmetric and has no loops in characteristic two. For each $`(a',b')`$ there is one $`z'`$, so $`D=m^2=d`$. Two vertices over the same $`(a,b)`$ have no common neighbour. Over different pairs a common neighbour solves one nontrivial affine equation for $`(a',b')`$, so $`h=m`$. Lemma 9 applies with $`u=u_1`$, the minimizer of $`F_1`$. This already gives $`\liminf m^2S_m\le C_1`$ and settles the question as stated.

**All large $`m`$.** On $`\mathbb Z/N`$ choose each pair $`\{s,-s\}`$, $`s\ne-s`$, independently with probability $`(1-m^{-1/4})/m`$ and join vertices whose difference is chosen. The degree $`D`$ is the same for all vertices. It has mean $`m^2(1-m^{-1/4})+O(1)`$ and variance $`O(m^2)`$, so $`D\le d`$ and $`D/d\to1`$ with probability tending to one. For $`x\ne0`$ the codegree is $`h(x)=\sum_w1[w\text{ and }w-x\text{ chosen}]`$. At most $`6`$ values of $`w`$ are special ($`2w=x`$, or $`w`$ or $`w-x`$ is its own inverse). Every other term is the product of two different selection variables. Each variable occurs in at most four terms, so each term shares a variable with at most six others, and the terms split into seven families of independent terms. The mean of each family is $`O(m)`$. By Bernstein's inequality and a union bound over $`x`$ and the families, all $`h(x)=m(1+o(1))`$ with probability tending to one. So admissible graphs exist for all large $`m`$, and Lemma 9 gives $`\limsup m^2S_m\le C_1`$. $`\blacksquare`$

## 9. Remarks

* **Where equality can hold.** Suppose $`d\xi^2\to C_1`$ along a subsequence as in Section 6. Then $`u=u_1`$, $`s=0`$ (the $`p_i`$ are asymptotically equal in mean square) and $`\mu_0=0`$ (large entries carry no weight in the limit).
  *Proof.* If $`u^3\gt 3/2`$, the limit exceeds $`5.4`$, so $`u^3\le3/2`$. Let $`X_0`$ be the minimum in (7.1). The proof of Lemma 8 gives

```math
C_1\ge\frac{e^u}u(1+r)\Big(\Phi-X_0+s\big(1-\tfrac{4u^3}6\big)\Big)\ge\frac{e^u}u(1+r)(\Phi-X_0)\ge F_1(u)\ge C_1 .
```

  So all of these are equalities. First, $`F_1(u)=C_1`$. The function $`u^2e^{-u}F_1'(u)=e^u(2u-1)-u^2+(u^4+2u^3)/6`$ tends to $`-1`$ at $`0`$ and has derivative $`e^u(2u+1)-2u+(2u^3+3u^2)/3\gt 0`$, so $`F_1`$ has exactly one minimizer and $`u=u_1`$. Second, $`u_1^3\lt 3/2`$, so the coefficient of $`s`$ is positive and $`s=0`$. Third, $`(1+r)(\Phi-X_0)=\Phi`$, which is equality in (7.1). For $`r\ge\frac14`$ inequality (7.1) is strict because $`e^u-u\gt 1`$. For $`0\lt r\lt \frac14`$ it is strict because $`0.581\lt 0.632`$. So $`r=0`$, and $`\mu_0\le r/2=0`$. $`\square`$
* **Finite sizes.** $`C_1`$ is a limit and not a lower bound at fixed $`m`$. The explicit graph of Section 8 with $`\tan^2\theta=u_1/d`$ has $`d\xi^2=3.5881\ldots\lt C_1`$ at $`m=8`$ and $`d\xi^2=3.8190\ldots\gt C_1`$ at $`m=64`$.
* **The $`K_{2,3}`$ cancellation of the note.** Two centers can cancel on one common triple. Lemma 3 and the rank bound show that this cannot happen on average at bounded $`d\xi^2`$. The rows restricted to the neighbourhood of a leaf $`j`$ span at most $`d`$ dimensions, and their weighted trace is fixed by the coherence that squeezing needs.
* **What is not claimed.** No rate of convergence, no statement for fixed $`m`$, and no statement for degrees other than $`N^{2/3}`$ or for several pulses.
