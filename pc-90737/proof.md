# Condensation of hard-core bosons on the cubic lattice at every filling and low temperature

## 1. Model and results

$\Lambda=(\mathbb Z/L\mathbb Z)^3$ with $L\ge 3$, $V=L^3$. At each site $b_x^2=0$, $n_x=b_x^\dagger b_x$, $b_xb_x^\dagger+b_x^\dagger b_x=1$, and operators at different sites commute. The Hamiltonian is

$$H=-\sum_{\{x,y\}}(b_x^\dagger b_y+b_y^\dagger b_x)-\mu\sum_x n_x .$$

$\langle A\rangle=\mathrm{Tr}(Ae^{-\beta H})/Z$ is the grand-canonical Gibbs state, $\tau=1/\beta$, and $n_0(L,\beta,\mu)=L^{-6}\sum_{x,y}\langle b_x^\dagger b_y\rangle$. The value $n_0(L,\infty,\mu)$ is the limit $\beta\to\infty$ at fixed $L$, which is the normalized trace over the ground eigenspace. Let $\rho=\langle n_x\rangle$ and $\nu=\min(\rho,1-\rho)$.

**Theorem 1.** Let $K\subset(-6,6)$ be compact, $m(\mu)=6-|\mu|$ and $\beta_0(\mu)=6000/m(\mu)^2$. Then

$$\liminf_{L\to\infty}\ \inf_{\mu\in K}\ \inf_{\beta_0(\mu)\le\beta\le\infty}\Bigl[n_0(L,\beta,\mu)-\frac{m(\mu)}{1250}\Bigr]\ \ge 0 .$$

In particular, for every $\mu\in(-6,6)$ and every $\beta\ge 6000/(6-|\mu|)^2$, $\liminf_{L\to\infty}n_0(L,\beta,\mu)\ge(6-|\mu|)/1250>0$, along all $L$ (odd and even). The case $K=\{\mu\}$ is the full Task. The value $\beta=\infty$ gives the ground states.

**Theorem 2 (density form).** Let $L_j\to\infty$, $\beta_j\in(0,\infty)$ and $\mu_j\in(-6,6)$ be sequences with $\nu_j\ge\nu_*>0$ and $\beta_j\nu_j^2\ge10$. Then $\liminf_j\,[n_0(L_j,\beta_j,\mu_j)-\nu_j/50]\ge0$.

At $\mu=0$ one has $\nu=1/2$, so Theorem 2 covers $\beta\ge40$ with the bound $1/100$.

**What is used from earlier work.** The folding of two copies (Lemma 1) and the opposite phases on the two channels are due to Misaki (Hexagon 2612.04243v2), who used them for ground states on the square lattice. The overall plan of the present proof is also Misaki's. In two dimensions and for ground states, the lemma "Cubic infrared bound and commutator moments" there gives the zero-temperature forms of Lemma 2 and Lemma 3 in momentum space, with the same commutator moment as in Lemma 4(a) ($M_p=8G+uD-4z\gamma_p$ in two dimensions). Misaki then combines this bound with the lower bound on $z$ and a variational trial state, maximizes mode by mode, and closes a scalar inequality in the density with a computer-checked argument. D'Ambrosio (Hexagon 2612.05908v2, Section "A trace comparison for two copies") proved the comparison for Gibbs states on general graphs, with its second variation in Duhamel form, and used it for the superfluid stiffness. So the comparison and the second variation in the proof of Lemma 2 are not new. We use them in momentum space, with the constant $G/2$. The general idea of proving positivity in a doubled system goes back to Ginibre (Commun. Math. Phys. 16, 310 (1970)). Benassi, Lees and Ueltschi (arXiv 1510.03215, Section 3) use it for the spin-1/2 XY model, where a suitable basis of the doubled site space makes the sums and differences of the spin operators entrywise nonnegative up to a sign. They obtain correlation inequalities, not an infrared bound or long-range order. All these steps are proved again here, so nothing depends on those preprints. New here are the extension of the occupation bound to positive temperature through log-convexity in imaginary time (Lemma 3), the two-sided correlation bound at every temperature (Lemma 5), the elimination of $\mu$ through $\delta$ with a product trial state (Lemma 6), the splitting of the thermal term (Lemma 7), and the closing of the three-dimensional inequality at every filling (Lemmas 8 and 9). A different route to condensation of lattice bosons at positive temperature by an infrared bound without reflection positivity is in Sankovich (arXiv 1806.01241), for weak repulsion and small chemical potential, not for the hard core.

**Reduction to $\mu\le0$.** The map $b_x\leftrightarrow b_x^\dagger$ sends $\mu$ to $-\mu$ up to a constant and $\rho$ to $1-\rho$. It keeps $\langle b_x^\dagger b_y\rangle$ for $x\ne y$, because these numbers are real and symmetric in $x,y$ ($H$ is a real symmetric matrix). It changes $n_0$ only through the diagonal terms, by at most $1/V$. So assume $\mu\le0$ and put $u=-\mu\in[0,6)$. Since $\partial\rho/\partial\mu\ge0$ (variance of the particle number) and $\rho=1/2$ at $\mu=0$, we have $\rho\le1/2$, hence $\nu=\rho$. Put $D=1-2\rho\in[0,1)$.

**Notation.** $p$ runs over $(2\pi/L)(\mathbb Z/L\mathbb Z)^3$ and avg means $V^{-1}\sum_p$. $b_p=V^{-1/2}\sum_x e^{ip\cdot x}b_x$.

- $a_p=\langle b_p^\dagger b_p\rangle$, $c_p=\langle b_pb_p^\dagger\rangle$, so $n_0=a_0/V$.
- $\gamma_p=\frac13\sum_\alpha\cos p_\alpha$, $w_p=\sum_\alpha\sin^2p_\alpha$.
- $G=\langle b_x^\dagger b_y\rangle$ and $z=\langle(1-2n_x)(1-2n_y)\rangle$ for nearest neighbours $x,y$. By the symmetries of the torus they do not depend on the bond, and $G$ is real.
- $x_+=\max(x,0)$.

**Positivity.** In the occupation basis $-H$ has nonnegative off-diagonal entries, so $e^{-\beta H}$ has nonnegative entries. The same holds for $b_x^\dagger b_y$. Hence $\langle b_x^\dagger b_y\rangle\ge0$ for all $x,y$.

## 2. Two copies

Take two copies of the system, with operators $b_{x1},b_{x2}$, the Hamiltonian $H^{(2)}=H_1+H_2$, and the product Gibbs state $\langle\cdot\rangle_2$. At each site use the basis

$$|e\rangle=|00\rangle,\quad |c\rangle=\tfrac{1}{\sqrt2}(|10\rangle+|01\rangle),\quad |s\rangle=\tfrac{i}{\sqrt2}(|10\rangle-|01\rangle),\quad |d\rangle=|11\rangle .$$

Let $P_c=|e\rangle\langle c|+|c\rangle\langle d|$ and $P_s=|e\rangle\langle s|+|s\rangle\langle d|$. Both have entries 0 and 1 in this basis.

The next lemma is the fold of Misaki. It is a special basis in the doubled system of Ginibre, as in Lemma 8 of arXiv 1510.03215.

**Lemma 1 (Misaki).** $b_1+b_2=\sqrt2\,P_c$ and $b_1-b_2=i\sqrt2\,P_s$ at each site. Therefore, for $x\ne y$,

$$b_{x1}^\dagger b_{y1}+b_{x2}^\dagger b_{y2}=P_{xc}^\dagger P_{yc}+P_{xs}^\dagger P_{ys},\qquad b_{x1}^\dagger b_{y2}+b_{x2}^\dagger b_{y1}=P_{xc}^\dagger P_{yc}-P_{xs}^\dagger P_{ys}.$$

The operator $n_1+n_2$ is diagonal. Put $E=n_1-n_2$ and $I=i(b_1^\dagger b_2-b_2^\dagger b_1)$. Then $E=-i|s\rangle\langle c|+i|c\rangle\langle s|$ and $I=|s\rangle\langle c|+|c\rangle\langle s|$. For $x\neq y$ both $I_xI_y+E_xE_y$ and $I_xI_y-E_xE_y$ have nonnegative entries.

*Proof.* We have $b_1|10\rangle=|00\rangle$, $b_1|11\rangle=|01\rangle$, $b_2|01\rangle=|00\rangle$, $b_2|11\rangle=|10\rangle$, and all other values are 0. So $(b_1+b_2)|c\rangle=\sqrt2|e\rangle$, $(b_1+b_2)|s\rangle=0$ and $(b_1+b_2)|d\rangle=|01\rangle+|10\rangle=\sqrt2|c\rangle$. Also $(b_1-b_2)|c\rangle=0$, $(b_1-b_2)|s\rangle=i\sqrt2|e\rangle$ and $(b_1-b_2)|d\rangle=|01\rangle-|10\rangle=i\sqrt2|s\rangle$. This gives the first two identities. The bilinear identities follow from

$$b_{x1}^\dagger b_{y1}+b_{x2}^\dagger b_{y2}=\tfrac12\bigl[(b_1+b_2)_x^\dagger(b_1+b_2)_y+(b_1-b_2)_x^\dagger(b_1-b_2)_y\bigr]$$

and the same formula with a minus sign for the second one. $n_1+n_2$ has the eigenvalues $0,1,1,2$ on $e,c,s,d$. Next, $E|c\rangle=\frac{1}{\sqrt2}(|10\rangle-|01\rangle)=-i|s\rangle$ and $E|s\rangle=i|c\rangle$. The operator $b_1^\dagger b_2-b_2^\dagger b_1$ maps $|01\rangle$ to $|10\rangle$ and $|10\rangle$ to $-|01\rangle$, so $I|c\rangle=|s\rangle$ and $I|s\rangle=|c\rangle$. Both $E$ and $I$ vanish on $e$ and $d$. The entries of $I_xI_y$ that flip $(c,s)$ at both sites are all 1. The entries of $E_xE_y$ at the same places are $(\mp i)(\mp i)=-1$ or $(-i)(i)=1$, and all other entries of both operators vanish. So the sum and the difference have entries 0 or 2. $\square$

By Lemma 1, $H^{(2)}$ in the folded basis is a real diagonal matrix minus a matrix $T$ with nonnegative entries. So $e^{-\beta H^{(2)}}$ has nonnegative entries in this basis.

**Lemma 2 (thermal infrared bound).** Let $g_p(s)=\langle e^{sH}b_p^\dagger e^{-sH}b_p\rangle$ and $h_p(s)=\langle e^{sH}b_pe^{-sH}b_p^\dagger\rangle$. For each axis $\alpha$ and every $\beta\in(0,\infty)$,

$$\mathrm{avg}\ \sin^2(p_\alpha)\int_0^\beta g_p(s)h_p(s)\,ds\ \le\ \frac G2 .$$

*Proof.* Let $e$ be the unit vector of axis $\alpha$. For real $\theta$ replace, for every $x$, the terms $P_{xc}^\dagger P_{x+e,c}$ in $-H^{(2)}$ by $e^{i\theta}P_{xc}^\dagger P_{x+e,c}$ and $P_{xs}^\dagger P_{x+e,s}$ by $e^{-i\theta}P_{xs}^\dagger P_{x+e,s}$, and the adjoint terms by the adjoints. Call the result $-H_\theta$. It is Hermitian. In the folded basis it has the same diagonal as $-H^{(2)}$, and by the triangle inequality the modulus of each off-diagonal entry is at most the corresponding entry of $-H^{(2)}$. Choose a constant $C$ so that the diagonal of $B=C-\beta H^{(2)}$ is nonnegative, and let $A=C-\beta H_\theta$. Then $|A_{ij}|\le B_{ij}$ for all $i,j$. So $|(A^n)_{ij}|\le(B^n)_{ij}$ for all $n$, and summing the exponential series gives

$$Z(\theta):=\mathrm{Tr}\,e^{-\beta H_\theta}\le\mathrm{Tr}\,e^{-\beta H^{(2)}}=Z(0).$$

So $Z''(0)\le0$. By Lemma 1, $H_\theta=H^{(2)}-(\cos\theta-1)T_\alpha-i\sin\theta\,X_\alpha$ with

$$T_\alpha=\sum_x\sum_{j=1,2}(b_{xj}^\dagger b_{x+e,j}+\mathrm{h.c.}),\qquad X_\alpha=\sum_x\bigl(b_{x1}^\dagger b_{x+e,2}+b_{x2}^\dagger b_{x+e,1}-\mathrm{h.c.}\bigr).$$

Put $J=-iX_\alpha$, which is Hermitian. Then $H_\theta=H^{(2)}+\theta J+\frac{\theta^2}2T_\alpha+O(\theta^3)$. Second-order (Duhamel) expansion of the exponential gives

$$0\ge\frac{Z''(0)}{\beta Z(0)}=\int_0^\beta\langle e^{sH^{(2)}}Je^{-sH^{(2)}}J\rangle_2\,ds-\langle T_\alpha\rangle_2 .$$

There are $V$ bonds in direction $\alpha$ because $L\ge3$, so $\langle T_\alpha\rangle_2=4VG$. Inserting $b_x=V^{-1/2}\sum_pe^{-ip\cdot x}b_p$ gives $\sum_xb_{x1}^\dagger b_{x+e,2}=\sum_pe^{-ip_\alpha}b_{p1}^\dagger b_{p2}$. Hence

$$X_\alpha=\sum_p(e^{-ip_\alpha}-e^{ip_\alpha})(b_{p1}^\dagger b_{p2}+b_{p2}^\dagger b_{p1}),\qquad J=-2\sum_p\sin p_\alpha\,(b_{p1}^\dagger b_{p2}+b_{p2}^\dagger b_{p1}).$$

The state is a product, and in each copy it conserves the particle number and the momentum. So in $\langle J(s)J\rangle_2$ only the pairings of $b_{p1}^\dagger b_{p2}$ with $b_{p2}^\dagger b_{p1}$, and the same with the copies exchanged, survive. Each gives $g_p(s)h_p(s)$. Thus $\langle J(s)J\rangle_2=8\sum_p\sin^2p_\alpha\,g_p(s)h_p(s)$, and dividing by $8V$ gives the claim. $\square$

## 3. From the time integral to occupations

**Lemma 3.** Let $M_p=\langle[b_p,[H,b_p^\dagger]]\rangle$. Then $c_p=a_p+D\ge a_p>0$ and $M_p\geq 0$, and

$$\mathrm{avg}\ \frac{w_p\,a_p^2(a_p+D)}{M_p+2\tau a_p}\ \le\ \frac{3G}4 .$$

*Proof.* Fix $p$ and drop the index. From $[b_x,b_y^\dagger]=\delta_{xy}(1-2n_x)$ we get $c-a=D\ge0$. The Gibbs matrix is positive definite and $b_p\ne0$, so $a>0$.

In an eigenbasis of $H$, $g(s)=Z^{-1}\sum_{k,l}e^{-(\beta-s)E_k}e^{-sE_l}|\langle l|b_p|k\rangle|^2$. This is a sum of exponentials in $s$ with nonnegative weights, so $g$ is convex and log-convex. By cyclicity of the trace, $h(s)=g(\beta-s)$. So $h$ has the same properties, and $h(0)=g(\beta)=c$, $h(\beta)=g(0)=a$.

Let $\epsilon^-=-g'(0)=-\langle[H,b_p^\dagger]b_p\rangle$ and $\epsilon^+=-h'(0)=-\langle[H,b_p]b_p^\dagger\rangle$. Since $\langle[H,b_pb_p^\dagger]\rangle=0$, $\epsilon^+=\langle b_p[H,b_p^\dagger]\rangle$, so $\epsilon^++\epsilon^-=M$. Since $h$ is convex and $h(\beta)=a\le c=h(0)$, we have $h'(0)\le(a-c)/\beta\le0$, so $\epsilon^+\ge0$ and $\epsilon^-\le M$.

Let $f=gh$. It is log-convex, $f(\beta-s)=f(s)$ and $f(0)=ac$. A convex function that is symmetric about $\beta/2$ has a nonpositive derivative at $0$. So $k:=-f'(0)/f(0)=\epsilon^-/a+\epsilon^+/c\ge0$. Moreover

$$k\,ac=c\,\epsilon^-+a\,\epsilon^+=aM+D\epsilon^-\le(a+D)M=cM,\qquad\text{so } 0\le k\le M/a .$$

By log-convexity $f(s)\ge ac\,e^{-ks}$. Using the symmetry and $(1-e^{-y})/y\ge1/(1+y)$ for $y>0$ (which is $e^y\ge1+y$), with $y=k\beta/2$,

$$\int_0^\beta f\,ds\ge2ac\int_0^{\beta/2}e^{-ks}ds\ge\frac{ac\,\beta}{1+k\beta/2}=\frac{2ac}{k+2\tau}\ge\frac{2a^2c}{M+2\tau a}.$$

For $k=0$ the second inequality is an equality. Insert this into Lemma 2 and add the three axes. $\square$

**Lemma 4 (sum rules).**
(a) $M_p=12G+uD-6z\gamma_p$. (b) $\mathrm{avg}\,a=\rho$ and $\mathrm{avg}\,\gamma a=G$. (c) $0\le G\le\rho$. (d) $a_p\le a_0$ for all $p$. (e) $\langle H\rangle/V=u\rho-6G$.

*Proof.* (a) Let $B_y=\sum_{x\sim y}b_x$. The terms of $H$ that contain $y$ are $-b_y^\dagger B_y-B_y^\dagger b_y+un_y$. With $[b_y,b_y^\dagger]=1-2n_y$ and $[n_y,b_y^\dagger]=b_y^\dagger$ this gives $[H,b_y^\dagger]=-B_y^\dagger(1-2n_y)+ub_y^\dagger$. Since $[b_y,n_y]=b_y$, $[b_y,[H,b_y^\dagger]]=2B_y^\dagger b_y+u(1-2n_y)$, with expectation $12G+uD$. For $x\sim y$, $[b_x,[H,b_y^\dagger]]=-(1-2n_x)(1-2n_y)$, with expectation $-z$. For other $x$ it is zero. So $M_p=V^{-1}\sum_{x,y}e^{ip\cdot(x-y)}\langle[b_x,[H,b_y^\dagger]]\rangle=12G+uD-z\sum_\alpha2\cos p_\alpha$.
(b) By Fourier inversion $\mathrm{avg}\,a=V^{-1}\sum_x\langle b_x^\dagger b_x\rangle$, and $\mathrm{avg}\,\cos(p_\alpha)a_p$ is the bond average of $\langle b_x^\dagger b_y\rangle$ in direction $\alpha$.
(c) $G\ge0$ by positivity, and $G\le(\langle n_x\rangle\langle n_y\rangle)^{1/2}=\rho$ by the Cauchy-Schwarz inequality.
(d) $a_p=\sum_x e^{ip\cdot x}\langle b_x^\dagger b_0\rangle$ up to the sign of $p$, and all $\langle b_x^\dagger b_0\rangle\ge0$.
(e) There are $3V$ bonds, and each contributes $-2G$. $\square$

The next bound is a correlation inequality of Ginibre type, proved by positivity in the doubled system. Misaki has the lower bound on $z$ for ground states. D'Ambrosio (Lemma "Product inequality") uses the same positivity for Gibbs states to prove a different correlation inequality.

**Lemma 5.** $|z-D^2|\le4G^2$.

*Proof.* Let $x\sim y$. By Lemma 1 the operators $I_xI_y\pm E_xE_y$ have nonnegative entries in the folded basis, and so has $e^{-\beta H^{(2)}}$. Therefore $\langle I_xI_y\rangle_2\ge|\langle E_xE_y\rangle_2|$. The product state gives $\langle E_xE_y\rangle_2=2(\langle n_xn_y\rangle-\rho^2)$. With $A=b_1^\dagger b_2$ we have $I_xI_y=A_xA_y^\dagger+A_x^\dagger A_y-A_xA_y-A_x^\dagger A_y^\dagger$. The last two terms change the particle number of each copy by 2 and have expectation 0. Each of the first two has expectation $G^2$. So $|\langle n_xn_y\rangle-\rho^2|\le G^2$. Finally $z=1-4\rho+4\langle n_xn_y\rangle=D^2+4(\langle n_xn_y\rangle-\rho^2)$. $\square$

**Lemma 6.** Let $\ell=\log2$, $\delta=G-\rho(1-\rho)+\tau\ell/6$ and $\hat G=\rho(1-\rho)+\delta\ge G$. Then

(a) $0\le\delta\le\rho^2+\tau\ell/6$.
(b) $M_p\le\hat M_p:=6D^2(1-\gamma_p)+12\hat G+12D\sqrt\delta+24\hat G^2|\gamma_p|$.
(c) $(6-u)\rho\ge(6-u)^2/24-\tau\ell$.

*Proof.* The product state with amplitude $\sqrt{1-r}|0\rangle+\sqrt r|1\rangle$ at every site, $0\le r\le1$, has energy per site $-6r(1-r)+ur$. By the Gibbs variational principle $\langle H\rangle-\tau S\le$ (energy of the product state), where the entropy satisfies $S\le V\ell$. With Lemma 4(e),

$$6G-u\rho\ \ge\ 6r(1-r)-ur-\tau\ell .$$

For $r=\rho$ this says $\delta\ge0$. The upper bound in (a) is $G\le\rho$. For $r=(6-u)/12\in(0,1/2]$ the right side is $(6-u)^2/24-\tau\ell$. With $G\le\rho$ this is (c). It also gives $6\delta\ge(6-u)^2/24+u\rho-6\rho(1-\rho)=(u-6D)^2/24$. The last identity holds because both sides are quadratic in $u$ with leading coefficient $1/24$, both have the linear coefficient $\rho-1/2$, and both have the constant term $\frac32-6\rho+6\rho^2$. So $|u-6D|\le12\sqrt\delta$ and $uD\le6D^2+12D\sqrt\delta$. By Lemma 5, $-6z\gamma\le-6D^2\gamma+24G^2|\gamma|$. Insert both into Lemma 4(a) and use $G\le\hat G$. $\square$

The field $u$ no longer appears in $\hat M$. This is what makes the final inequality a two-parameter problem.

## 4. The main finite-volume inequality

For $\kappa>0$ and $\lambda>0$ let $\theta_p=(1-\kappa(1-\gamma_p))_+$, and for $w_p>0$ let

$$s_p=\sup_{a\ge0}\Bigl[\theta_pa-\frac{\lambda w_p}{\hat M_p}a^2(a+D)\Bigr].$$

Let $Q=\{p:w_p=0\}$. It contains $0$ and is contained in $\{0,\pi\}^3$. Let

$$\Theta(\kappa)=1+3\bigl(1-\tfrac23\kappa\bigr)_++3\bigl(1-\tfrac43\kappa\bigr)_++(1-2\kappa)_+ .$$

This is the sum of $\theta$ over $\{0,\pi\}^3$, where $1-\gamma$ takes the values $0,\frac23,\frac43,2$ with multiplicities $1,3,3,1$.

**Lemma 7.** For all $\kappa,\lambda>0$, all $L\ge3$, all $\beta\in(0,\infty)$ and $u\in[0,6)$,

$$n_0\,\Theta(\kappa)\ \ge\ \rho-\Bigl\{\frac1V\sum_{p\notin Q}\Bigl(s_p+\frac{\tau\theta_p^2}{2\lambda w_p}\Bigr)+\kappa(\rho-G)+\frac34\lambda G\Bigr\}.$$

*Proof.* First we show, for $w>0$, $a\ge0$, $\theta\ge0$ and $\hat M>0$,

$$\theta a\le\frac{\lambda w\,a^2(a+D)}{\hat M+2\tau a}+s+\frac{\tau\theta^2}{2\lambda w}.\qquad(1)$$

For $a=0$ this is clear, since $s\ge0$. For $a>0$ let $X=a^2(a+D)/\hat M$ and $Y=a(a+D)/(2\tau)$. Then $a^2(a+D)/(\hat M+2\tau a)=XY/(X+Y)=q^2X+(1-q)^2Y$ with $q=Y/(X+Y)\in[0,1]$. Since $q\le1$, $q^2X\ge(qa)^2(qa+D)/\hat M$. Since $D\ge0$, $(1-q)^2Y\ge((1-q)a)^2/(2\tau)$. Write $\theta a=\theta qa+\theta(1-q)a$. The part with $qa$ is at most $s$ by definition of $s$. The part with $a'=(1-q)a$ is at most $\sup_{a'}[\theta a'-\lambda wa'^2/(2\tau)]=\tau\theta^2/(2\lambda w)$. This proves (1).

$\hat M_p>0$ because $\hat G\ge\rho(1-\rho)>0$. By Lemma 4(b), $\mathrm{avg}\,(1-\kappa(1-\gamma))a=\rho-\kappa(\rho-G)$, so $\rho-\kappa(\rho-G)\le\mathrm{avg}\,\theta a$. For $p\in Q$ use $a_p\le a_0=Vn_0$. The total contribution of $Q$ is at most $n_0\Theta(\kappa)$. For $p\notin Q$ use (1). By Lemma 3 and $M\le\hat M$ the first terms on the right of (1) contribute at most $\frac34\lambda G$. $\square$

## 5. The limiting inequality

For $\rho\in(0,\frac12]$, $\tau\ge0$ and $\delta\ge0$ define $\hat G,D,\hat M,s$ by the formulas above, now for $p\in[-\pi,\pi]^3$, and

$$F=\int\Bigl(s_p+\frac{\tau\theta_p^2}{2\lambda w_p}\Bigr)\frac{dp}{(2\pi)^3}+\kappa\bigl(\rho^2-\delta+\tfrac{\tau\ell}6\bigr)+\frac34\lambda\hat G .$$

Note that $\rho-G=\rho^2-\delta+\tau\ell/6$.

**Proposition.** Let $\rho\in(0,\frac12]$, $0\le\tau\le\rho^2/10$ and $0\le\delta\le\rho^2+\tau\ell/6$. Then there are $\kappa,\lambda>0$ with $(\rho-F)/\Theta(\kappa)\ge\rho/50$.

Write $\delta=f\rho^2$. Then $0\le f\le1+\ell/60<1.02$. The proof is Lemma 8 for $\rho\le1/200$ and Lemma 9 for $1/200\le\rho\le1/2$.

**Lemma 8 (small filling).** For $\rho\le1/200$ take $\kappa=1/(4\rho)$ and $\lambda=1/4$. Then $\Theta(\kappa)=1$ and $F\le\frac{49}{50}\rho$.

*Proof.* $\kappa\ge50$, so $\Theta=1$. Let $\eta=4\rho\le\frac1{50}$. On the support of $\theta$ we have $1-\gamma<\eta$, so $1-\cos p_\alpha<3\eta\le0.06$ for each $\alpha$. Since $\cos x\le1-\frac{x^2}2+\frac{x^4}{24}$ and the right side at $x^2=0.1213$ is at most $0.94$, and $\cos$ decreases on $[0,\pi]$, we get $p_\alpha^2\le0.1213$. From $1-\cos x\ge\frac{x^2}2(1-\frac{x^2}{12})$ we get $1-\cos p_\alpha\ge qp_\alpha^2$ with $q=\frac12(1-\frac{0.1213}{12})$. Hence on the support

$$1-\gamma\ge\tfrac q3|p|^2,\qquad\theta\le1-|p|^2/R^2,\quad R^2=\frac{3\eta}q,\qquad w=\sum_\alpha(1-\cos p_\alpha)(1+\cos p_\alpha)\ge(2-3\eta)q|p|^2 .$$

Therefore

$$\int\frac{\theta^2}w\frac{dp}{(2\pi)^3}\le\frac1{(2-3\eta)q}\cdot\frac{4\pi}{8\pi^3}\int_0^R\Bigl(1-\frac{r^2}{R^2}\Bigr)^2dr=\frac1{(2-3\eta)q}\cdot\frac{8R}{15}\cdot\frac1{2\pi^2}.$$

Dropping the cubic term, $s\le\sup_a[\theta a-\lambda wDa^2/\hat M]=\theta^2\hat M/(4\lambda Dw)$. On the support $6D^2(1-\gamma)\le6\eta=24\rho$. With $\delta\le1.02\rho^2$ and $\sqrt{1.02}\le1.01$ we get $\hat G\le\rho(1+\frac\rho{50})$ and $\hat M\le K\rho$ with $K=24+12(1+\frac\rho{50})+12.12+24\rho(1+\frac\rho{50})^2$. Also $D\ge1-2\rho$. Therefore, with $R=R(\rho)$ of order $\sqrt\rho$,

$$\frac F\rho\le\frac{K}{(1-2\rho)(2-3\eta)q}\cdot\frac{8R}{15\cdot2\pi^2}+\frac14+\frac{\ell}{240}+\frac3{16}\Bigl(1+\frac\rho{50}\Bigr)+\frac{\rho}{5}\cdot\frac{1}{(2-3\eta)q}\cdot\frac{8R}{15\cdot2\pi^2}.$$

The five terms come from $s$, from $\kappa\rho^2$, from $\kappa\tau\ell/6\le\rho\ell/240$, from $\frac34\lambda\hat G$, and from $\tau/(2\lambda)=2\tau\le\rho^2/5$. Every factor is nondecreasing in $\rho$. At $\rho=\frac1{200}$ the sum is below $0.918$ (claim 4 of the checker, exact rational arithmetic with rational bounds for $\pi^2$, $\ell$ and the square root). $\square$

**Lemma 9 (certificate).** For $\frac1{200}\le\rho\le\frac12$ the Proposition holds with $\kappa,\lambda$ taken from `certificate.json`.

*Proof.* The certificate is a list of 83 cells $\rho\in[r_0,r_1]$, $f\in[f_0,f_1]$, each with rational $\kappa,\lambda$ and a grid size $N$. The checker verifies that the cells cover $[\frac1{200},\frac12]\times[0,1+\frac\ell{60}]$. On one cell it bounds $F/\rho$ from above by the sum of these terms.

1. $\hat M$ is at most $\hat M^*(\gamma)=6D_1^2(1-\gamma)+12\hat G_1+12D_1r_1\sqrt{f_1}+24\hat G_1^2|\gamma|$ with $D_1=1-2r_0$ and $\hat G_1=r_1(1-r_1)+f_1r_1^2$. Here $\hat G=\rho(1-\rho)+f\rho^2$ increases in $f$, and in $\rho$ because $1-2\rho+2f\rho\ge0$.
2. $s$ decreases in $D$ and in $w$ and increases in $\hat M$ and $\theta$. So $s\le s^*$, computed with $D_0=1-2r_1$, $\hat M^*$, and bounds of $\theta,w$ on momentum cells. Then $\frac1\rho\int s\le\frac1{r_0}\int s^*$.
3. $\kappa(\rho^2-\delta)/\rho=\kappa\rho(1-f)\le\kappa r_1(1-f_0)_+$, $\ \kappa\tau\ell/(6\rho)\le\kappa r_1\ell/60$, $\ \frac{\tau}{2\lambda\rho}\int\theta^2/w\le\frac{r_1}{20\lambda}\int\theta^2/w$.
4. $\frac34\lambda\hat G/\rho=\frac34\lambda(1-\rho(1-f))\le\frac34\lambda\max\{1-r_0(1-f_1),1-r_1(1-f_1)\}$.

*Momentum integrals.* The integrands are even in each $p_\alpha$ and symmetric under permutations. With $p=\pi t$ the average over the torus is $\int_{[0,1]^3}dt$. If $\kappa>\frac32$, then $\theta=0$ as soon as one $\cos p_\alpha\le1-\frac3\kappa$, and the cube is cut to $[0,t_*]^3$ with a rational $t_*$ such that $\cos\pi t_*\le1-\frac3\kappa$ is verified. The cube is divided into $N^3$ equal cubes. On $[t_i,t_{i+1}]$ the cosine is between its values at the ends, and $\sin^2\pi t$ is at least the smaller of its end values, because the sine is concave and nonnegative on $[0,\pi]$. This gives bounds of $\gamma$, $\theta$ and $w$ on each small cube. The upper bound of $\gamma$ is cut at 1, so $1-\gamma$ is never negative. $\hat M^*$ is convex in $\gamma$, so its maximum on an interval is at an end.

*The supremum.* For $r=\lambda w/\hat M^*$ and any $b\ge0$ convexity gives $a^3\ge3b^2a-2b^3$ and $a^2\ge2ab-b^2$ for $a\ge0$. If $3rb^2+2rD_0b\ge\theta$, then $\theta a-ra^2(a+D_0)\le2rb^3+rD_0b^2$ for all $a\ge0$. The checker chooses $b$ close to the maximizer, verifies the condition, and uses this bound.

*Small cubes with $w=0$ in the closure.* These are the cubes at the corners of $[0,1]^3$ (only at $0$ when $t_*<1$). Let $h=\pi t_1$ be their side in $p$ and let $y$ be the distance vector from the corner. The sine is concave, so $\sin y_\alpha\ge y_\alpha\sin(h)/h$ and $w\ge|y|^2(\sin h/h)^2$. The cube is contained in an octant of the ball of radius $\sqrt3h$, so $\int|y|^{-1}dy\le\frac{3\pi h^2}4$ and $\int|y|^{-2}dy\le\frac{\sqrt3\pi h}2$. With $s\le\sup_a[\theta a-ra^3]=\frac2{3\sqrt3}\theta^{3/2}r^{-1/2}$ this bounds both integrals there.

*Rounding.* Cosines at the nodes are enclosed in rational arithmetic by Taylor polynomials with a rational enclosure of $\pi$. All array operations are double precision, and each result is moved outward by one unit in the last place, which contains the exact value because the basic operations and the square root are correctly rounded. Sums carry an explicit relative error bound. The remaining arithmetic is exact.

The checker finds $F\le0.9764\rho$ and $(1-F/\rho)/\Theta(\kappa)\ge0.0235>\frac1{50}$ on every cell (claim 5). $\square$

## 6. Passage to large volume

**Lemma 10.** There is a constant $C$ with $V^{-1}\sum_{p\notin Q}w_p^{-5/4}\le C$ for all $L\ge3$.

*Proof.* Let $p_\alpha=2\pi k_\alpha/L$ and let $d_\alpha\in\frac12\mathbb Z_{\ge0}$ be the distance from $k_\alpha$ to $\frac L2\mathbb Z$. The distance from $p_\alpha$ to $\pi\mathbb Z$ is $2\pi d_\alpha/L\le\frac\pi2$, so $|\sin p_\alpha|\ge\frac2\pi\cdot\frac{2\pi d_\alpha}L=\frac{4d_\alpha}L$. Each value of $d_\alpha$ occurs for at most 4 residues $k_\alpha$. So the sum over $p\notin Q$ is at most $64(L/4)^{5/2}\sum|d|^{-5/2}$ over the nonzero $d\in(\frac12\mathbb Z_{\ge0})^3$ with $d_\alpha\le L/4$. Write $d=m/2$ and let $k=\max_\alpha m_\alpha$, so $1\le k\le L/2$ and $|d|\ge k/2$. At most $(k+1)^3-k^3\le7k^2$ points $m$ have this maximum. So the last sum is at most $\sum_{k\le L/2}7k^2(k/2)^{-5/2}=7\cdot2^{5/2}\sum_{k\le L/2}k^{-1/2}\le7\cdot2^{5/2}\cdot2(L/2)^{1/2}=56L^{1/2}$. The total is at most $64\cdot2^{-5}\cdot56\,L^3=112L^3$, so $C=112$ works. $\square$

**Proof of Theorem 2.** By the reduction in Section 1 assume $u_j=-\mu_j\in[0,6)$ and $\nu_j=\rho_j$. If the statement fails, there are $\varepsilon>0$ and a subsequence with $n_0\le\rho_j/50-\varepsilon$. The numbers $\rho_j\in[\nu_*,\frac12]$, $\tau_j\in[0,\rho_j^2/10]$ and $\delta_j\in[0,\rho_j^2+\tau_j\ell/6]$ (Lemma 6(a)) are bounded. Pass to a subsequence with limits $\rho,\tau,\delta$. The limits satisfy the hypotheses of the Proposition. Take the $\kappa,\lambda$ it gives for $(\rho,\tau,\delta)$ and apply Lemma 7 with these fixed $\kappa,\lambda$ to every member of the sequence.

*Convergence of the momentum sum.* For $p\in[-\pi,\pi)^3$ let $[p]_j$ be the nearest grid point of the torus of side $L_j$ below $p$ in each coordinate, and let $\phi_j(p)$ be the summand of Lemma 7 at $[p]_j$, or $0$ if $[p]_j\in Q$. Then the sum is $\int\phi_j\,dp/(2\pi)^3$. Let $w_p>0$. Then $[p]_j\to p$, and the arguments $\theta,w,D,\hat M,\tau$ at $[p]_j$ converge to their values at $p$ for the limit parameters. Near these values $\lambda w/\hat M$ is bounded below by a positive number, so the supremum defining $s$ may be taken over a fixed bounded interval of $a$. It is therefore continuous in its arguments. So $\phi_j\to\phi$ almost everywhere, where $\phi$ is the integrand of $F$ at the limit parameters. Moreover $\theta\le1$ and $\hat M\le M_*$ for a constant $M_*$, so $0\le\phi_j\le(M_*/(\lambda w))^{1/2}+\tau_j/(2\lambda w)\le C_1/w$ at the grid point, because $w\le3$. By Lemma 10 the $\phi_j$ are bounded in $L^{5/4}$, so they are uniformly integrable, and $\int\phi_j\to\int\phi$ by Vitali's theorem.

*Conclusion.* $\rho_j-G_j\to\rho^2-\delta+\tau\ell/6$ and $\lim G_j=\hat G-\tau\ell/6\le\hat G$. So Lemma 7 gives $\liminf_jn_0\,\Theta(\kappa)\ge\rho-F$, and by the Proposition $\liminf_jn_0\ge\rho/50=\lim_j\rho_j/50$. This contradicts $n_0\le\rho_j/50-\varepsilon$. $\square$

**Proof of Theorem 1.** Suppose it fails. Then there are $\varepsilon>0$, $L_j\to\infty$, $\mu_j\in K$ and $\beta_j\in[\beta_0(\mu_j),\infty]$ with $n_0\le m_j/1250-\varepsilon$, where $m_j=6-|\mu_j|$. At fixed $L$ the value at $\beta=\infty$ is the limit of the values at finite $\beta$, so after replacing $\varepsilon$ by $\varepsilon/2$ we may take all $\beta_j$ finite. By particle-hole symmetry take $\mu_j\le0$, which changes $n_0$ by at most $1/V$. Lemma 6(c) with $\tau_j\le m_j^2/6000$ gives

$$\rho_j\ge\frac{m_j}{24}-\frac{\tau_j\ell}{m_j}\ge xm_j,\qquad x=\frac1{24}-\frac\ell{6000}>0.04155 .$$

So $\rho_j\ge x\min_Km>0$ and $\beta_j\rho_j^2\ge6000x^2>10$. Theorem 2 applies and gives $\liminf_j[n_0-\rho_j/50]\ge0$. Since $\rho_j/50\ge xm_j/50\ge m_j/1250$, this contradicts $n_0\le m_j/1250-\varepsilon/2$ up to terms of order $1/V$. The numerical facts $6000x^2\ge10$ and $x/50\ge1/1250$ are claim 6 of the checker. $\square$

## 7. Scope

- The proof uses only hopping between nearest neighbours on the cubic torus, the hard core and the grand-canonical state. It uses no reflection positivity, no staggered term and no symmetry-breaking field. Odd and even $L$ are treated together.
- The minimal $L$ after which the bound holds is not given explicitly. Only the limit inferior is bounded.
- The constants are not optimized. The true critical temperature is much higher than $1/\beta_0$.
- The theorem is specific to three dimensions in one place, the integrability of $1/w$ with exponent larger than 1 (Lemma 10 and the term $\tau\theta^2/w$), and in the numerical inequality of Section 5.
