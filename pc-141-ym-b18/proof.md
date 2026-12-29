# The string tension of 3D U(1) lattice gauge theory is at least an Ising interface tension

This text gives the full argument for the results listed in `README.md` (PC-141, block YM-B18).

## 0. Setting and results

**Model.** $`\Lambda`$ is a finite box of $`\mathbb{Z}^3`$ with free boundary. The links carry independent Haar angles, and the weight is $`\exp(b\sum_p\cos\theta_p)`$ with $`b\gt 0`$ and every plaquette counted once. $`S`$ is a finite non-empty set of plaquettes of $`\Lambda`$ in one coordinate plane, $`|S|`$ is its number of plaquettes, and $`\theta_S=\sum_{p\in S}\theta_p`$ with parallel orientations. If $`S`$ fills an $`R\times T`$ rectangle $`C`$, then $`\theta_S=\theta_C`$ and $`|S|=RT`$. Put $`W_{\Lambda,b}(S)=\langle\cos\theta_S\rangle_{\Lambda,b}`$. This is the quantity of the problem statement.

**Bessel weights.** $`w(n)=I_n(b)`$ for $`n\in\mathbb{Z}`$, so $`e^{b\cos\theta}=\sum_n w(n)e^{in\theta}`$. Put

```math
\kappa(b)=\tfrac12\log\frac{I_0(b)}{I_1(b)},\qquad e^{-2\kappa(b)}=\frac{I_1(b)}{I_0(b)}.
```

**Ising model.** The weight is $`\exp(K\sum_{\langle xy\rangle}s_xs_y)`$, every nearest-neighbour bond counted once, on $`\mathbb{Z}^3`$. $`m^*(K)=\langle s_0\rangle^+_K`$ and $`K_c=\inf\{K\gt 0:m^*(K)\gt 0\}`$. For integers $`L_1,L_2\ge3`$, $`N\ge1`$ let $`Z^{++}_{L_1,L_2,N}(K)`$ and $`Z^{+-}_{L_1,L_2,N}(K)`$ be the partition functions on the slab $`T_{L_1}\times T_{L_2}\times\{1,\dots,N\}`$ (periodic in the first two directions), with fixed spins $`+1`$ in layer $`0`$ and fixed spins $`+1`$, respectively $`-1`$, in layer $`N+1`$. Define

```math
\tau_N(K)=\limsup_{L_1=L_2\to\infty}\frac{-1}{L_1L_2}\log\frac{Z^{+-}_{L_1,L_2,N}(K)}{Z^{++}_{L_1,L_2,N}(K)},\qquad \tau(K)=\lim_{N\to\infty}\tau_N(K).
```

The limit exists because $`\tau_N`$ is non-increasing in $`N`$ (Lemma 5). Lemma 7 shows that $`\tau(K)`$ is the usual interface tension of the 3D Ising model, defined in (8.12) of arXiv:2509.02850 with step boundary conditions on the sides and with the height sent to infinity before the area. The explicit bounds below do not need Lemma 7.

**Theorem 1 (comparison).** For all $`b\gt 0`$, all $`\Lambda`$ and $`S`$ as above, and all $`L_1,L_2\ge3`$ and $`N\ge1`$ such that, with $`S`$ horizontal, the sides of $`\Lambda`$ have at most $`L_1-1`$ and $`L_2-1`$ cells and its height has at most $`N`$ cells (so that $`\Lambda`$ embeds in the slab $`T_{L_1}\times T_{L_2}\times[0,N]`$),

```math
0\le W_{\Lambda,b}(S)\le\Bigl(\frac{Z^{+-}_{L_1,L_2,N}(\kappa(b))}{Z^{++}_{L_1,L_2,N}(\kappa(b))}\Bigr)^{|S|/(L_1L_2)}.
```

Hence $`W_{\Lambda,b}(S)\le\exp(-\tau(\kappa(b))\,|S|)`$.

**Theorem 2 (explicit area law).** Let $`b_*`$ be the unique solution of $`\kappa(b_*)=K_c`$. For $`0\lt b\lt b_*`$, all $`\Lambda`$ and all $`S`$,

```math
W_{\Lambda,b}(S)\le e^{-s(b)|S|},\qquad s(b)=\frac{2(\kappa(b)-K_c)^2}{\kappa(b)}\gt 0 .
```

The same holds with $`K_c`$ replaced by $`K_1=0.252731\ldots`$ (half the lattice Green integral) for all $`b`$ with $`\kappa(b)\gt K_1`$, in particular for $`0\lt b\le1.5290`$. In this form no numerical input is used. The value of $`K_1`$ rests on a quoted classical identity, Watson's closed form (Q4).

**Theorem 3 (rate from the 2D Ising model).** For $`\kappa(b)\gt \frac12\log(1+\sqrt2)`$, in particular for $`0\lt b\le0.9116`$, $`W_{\Lambda,b}(S)\le e^{-s_2(b)|S|}`$ with $`s_2(b)=2\kappa(b)-\log\coth\kappa(b)\gt 0`$. This is better than Theorem 2 only for small $`b`$ (below about $`0.78`$ when $`K_1`$ is used, see claim 5).

**Known bound on the other side.** $`W_{\Lambda,b}(C)\ge(I_1(b)/I_0(b))^{RT}=e^{-2\kappa(b)RT}`$ for every $`b\gt 0`$ and every free box. This is item 2 of Theorem 2 of issue #7343 and a classical consequence of Ginibre's inequality. It is restated in Section 5 for comparison only and is not a result of this text.

**Proposition 4.** $`I_1(b)/I_0(b)\lt \tanh(b/2)`$ for all $`b\gt 0`$. So $`\kappa(b)`$ is larger than $`\operatorname{artanh}(e^{-b})`$, the Ising coupling that comes out if one first replaces U(1) by its subgroup $`\mathbb{Z}_4`$.

**Corollary 5 (groups containing the scalars).** Let $`G\subseteq U(n)`$ be a closed group that contains all scalars of modulus one, with weight $`\exp(\beta\sum_p\operatorname{Re}\operatorname{Tr}U_p)`$ on $`\Lambda`$. Then $`|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|\le n\,W_{\Lambda,n\beta}(C)`$, so Theorems 1 to 3 at $`b=n\beta`$ bound rectangular loops of $`G`$. (The comparison is Fröhlich's. It is proved in full in Section 7.)

Theorem 2 has no prefactor and no perimeter term. That feature is not special to this proof. For this model it follows from reflection positivity as soon as an asymptotic area law is known. The content is the value of the rate and the range of $`b`$.

## 1. Facts that are quoted

(Q1) *Ginibre's inequality* (Commun. Math. Phys. 16 (1970) 310, in the form (2.1) of arXiv:2611.38488). For a probability measure proportional to $`\exp(\sum_AJ_A\cos(A\cdot\phi))d\phi`$ on a torus, with finitely many integer vectors $`A`$ and $`J_A\ge0`$, every $`\langle\cos(B\cdot\phi)\rangle`$ with $`B`$ an integer vector is non-negative and non-decreasing in every $`J_A`$.

(Q2) *Mean-field lower bound* (Duminil-Copin and Tassion, arXiv:1502.03050, Theorem 2.1 item 1). $`m^*(K)^2\ge1-(K_c/K)^2`$ for $`K\gt K_c`$. In that paper the plus state is the limit $`h\downarrow0`$ of the infinite-volume states with free boundary and field $`h`$. Here $`\langle\cdot\rangle^+`$ is the limit of boxes with plus boundary. Lemma 3a shows that both give the same $`m^*(K)`$, so also the same $`K_c`$.

(Q3) *Exact correlation length of the planar Ising model* (Beffara and Duminil-Copin, arXiv:1010.0526, Theorem 2). For the square lattice Ising model at coupling $`K'\lt \frac12\log(1+\sqrt2)`$, $`-\frac1n\log\langle s_0s_{ne_1}\rangle\to\mu(K')`$, where $`\cosh\mu(K')=\sinh2K'+\frac1{\sinh2K'}-1`$ and $`\mu(K')\gt 0`$. (Take $`a=(1,0)`$ there, so $`\mu=\operatorname{arcsinh}s`$ with $`1+\sqrt{1+s^2}=\sinh2K'+1/\sinh2K'`$.) Used only for Theorem 3.

(Q4) *Watson's integral*: $`\pi^{-3}\int_{[0,\pi]^3}(3-\cos u-\cos v-\cos w)^{-1}=(18+12\sqrt2-10\sqrt3-7\sqrt6)\,\theta_3(0,e^{-\pi\sqrt6})^4=0.505462\ldots`$ This is Watson's result of 1939, quoted from the MathWorld page on Watson's triple integrals. The review arXiv:1004.1435 (Section 1.1) attributes it to Watson and gives the form $`\frac{\sqrt3-1}{32\pi^3}[\Gamma(\frac1{24})\Gamma(\frac{11}{24})]^2`$ for three times this integral. `verify.py` checks that both forms agree to 40 digits. It also compares $`K_1`$ to 40 digits with a direct quadrature that does not use the closed form. For this, the integral over $`v`$ and $`w`$ is done first: for $`a\gt 2`$, $`\pi^{-2}\int_{[0,\pi]^2}(a-\cos v-\cos w)^{-1}dv\,dw=\frac2{\pi a}\mathbf K(2/a)=1/\operatorname{agm}(a,\sqrt{a^2-4})`$, by the classical formula $`\mathbf K(k)=\pi/(2\operatorname{agm}(1,\sqrt{1-k^2}))`$. With $`a=3-\cos u`$ one integral over $`u`$ remains. The quadrature is a test, not an enclosure. The end point $`1.5290`$ in Theorem 2 leaves a margin $`\kappa(1.5290)-K_1\gt 5.0\cdot10^{-6}`$, so it rests on the closed form. Used only for the number $`K_1`$.

## 2. Correlation lemmas for the Ising model

Let $`V`$ be a finite set of $`\pm1`$ spins. System A has couplings $`J_{xy}`$ and fields $`h_x`$. System B has couplings $`J'_{xy}`$ and fields $`h'_x`$. Assume $`|J'_{xy}|\le J_{xy}`$ and $`|h'_x|\le h_x`$. Fixed boundary spins count as fields.

**Lemma 1.** For all $`x\ne y`$ in $`V`$:

(a) $`|\langle s_x\rangle_B|\le\langle s_x\rangle_A`$ and $`|\langle s_xs_y\rangle_B|\le\langle s_xs_y\rangle_A`$.

(b) $`\langle s_xs_y\rangle_A-\langle s_xs_y\rangle_B\ge\bigl|\langle s_x\rangle_B\langle s_y\rangle_A-\langle s_x\rangle_A\langle s_y\rangle_B\bigr|`$.

*Proof.* Take independent copies $`s`$ from A and $`s'`$ from B, and put $`p_x=s_x+s'_x`$, $`q_x=s_x-s'_x`$. Then

```math
Js_xs_y+J's'_xs'_y=\tfrac14(J+J')(p_xp_y+q_xq_y)+\tfrac14(J-J')(p_xq_y+q_xp_y),\qquad hs_x+h's'_x=\tfrac12(h+h')p_x+\tfrac12(h-h')q_x.
```

All coefficients are $`\ge0`$. Expand the exponential of the total energy. Every term is a product over sites of $`p_x^kq_x^l`$ with a non-negative coefficient. For one site, summed over the four values of $`(s_x,s'_x)`$: $`p_xq_x=0`$ always, and the sums of $`p_x^k`$ and of $`q_x^l`$ vanish for odd powers and are non-negative for even powers. So every polynomial in the $`p`$ and $`q`$ with non-negative coefficients has a non-negative expectation. Now $`s_x\pm s'_x`$ are $`p_x`$ and $`q_x`$, $`s_xs_y+s'_xs'_y=\frac12(p_xp_y+q_xq_y)`$ and $`s_xs_y-s'_xs'_y=\frac12(p_xq_y+q_xp_y)`$. This gives (a). For (b) note $`s'_xs_y-s_xs'_y=\frac12(p_xq_y-q_xp_y)`$. Since $`p_xq_y`$ and $`q_xp_y`$ have non-negative expectations, the modulus of the expectation of their difference is at most the expectation of their sum, and by independence $`\langle s'_xs_y-s_xs'_y\rangle=\langle s_x\rangle_B\langle s_y\rangle_A-\langle s_x\rangle_A\langle s_y\rangle_B`$. ∎

**Lemma 2.** Give the slab of Section 0 (or any finite graph with fixed boundary spins) non-negative bond couplings $`J=(J_e)`$. Then $`Z^{+-}_J/Z^{++}_J`$ is non-increasing in every $`J_e`$.

*Proof.* The derivative of $`\log Z^{+-}_J-\log Z^{++}_J`$ in $`J_e`$ is the difference of the expectations of the bond energy in the two systems. A bond energy is $`s_xs_y`$ inside, $`\pm s_x`$ at the boundary. System B with $`+-`$ boundary has the same couplings and fields of the same modulus as system A with $`++`$ boundary. Lemma 1(a) shows that the difference is $`\le0`$. ∎

**Lemma 3.** Let $`Q`$ be a finite box with all outside neighbours fixed to $`+1`$ and coupling $`K\gt 0`$ on every bond. Then $`\langle s_x\rangle\ge m^*(K)`$ for all $`x\in Q`$.

*Proof.* A larger box $`Q'`$ with plus boundary has a smaller magnetisation at $`x`$. Indeed a site field $`h\ge0`$ added on $`Q'\setminus Q`$ increases it by Lemma 1(a), and $`h\to\infty`$ gives the box $`Q`$. The limit over growing boxes is $`m^*(K)`$ by definition of the plus state and translation invariance. ∎

**Lemma 3a.** Let $`K\gt 0`$. The limit of $`\langle s_0\rangle`$ over boxes with plus boundary equals $`\lim_{h\downarrow0}M^f(h)`$, where $`M^f(h)`$ is the infinite-volume limit of $`\langle s_0\rangle`$ over boxes with free boundary and field $`h`$ on every site.

*Proof.* For $`h\ge0`$ let $`M^f(h)=\sup_\Lambda\langle s_0\rangle^{f}_{\Lambda,h}`$ and $`M^+(h)=\inf_\Lambda\langle s_0\rangle^+_{\Lambda,h}`$. By Lemma 1(a) these are the infinite-volume limits, both are non-decreasing in $`h`$, and $`M^f\le M^+`$. The functions $`|\Lambda|^{-1}\log Z_{\Lambda,h}`$ are convex in $`h`$ and have the same limit $`\psi(h)`$ for both boundary conditions, since the boundary changes $`\log Z`$ by $`O(|\partial\Lambda|)`$. Their derivatives are the averages of $`\langle s_x\rangle`$ over $`\Lambda`$, which are at most $`M^f(h)`$ in the free case and at least $`M^+(h)`$ in the plus case. At every $`h\gt 0`$ where the convex function $`\psi`$ is differentiable the derivatives converge to $`\psi'(h)`$. So $`M^+(h)\le\psi'(h)\le M^f(h)`$ and hence $`M^f(h)=M^+(h)`$ for all $`h\gt 0`$ outside a countable set. By monotonicity $`\lim_{h\downarrow0}M^f(h)=\lim_{h\downarrow0}M^+(h)=\inf_{h\gt 0}\inf_\Lambda\langle s_0\rangle^+_{\Lambda,h}=\inf_\Lambda\inf_{h\gt 0}\langle s_0\rangle^+_{\Lambda,h}=\inf_\Lambda\langle s_0\rangle^+_{\Lambda,0}`$, where the last step is continuity in $`h`$ on a finite box. ∎

## 3. Proof of Theorem 1

**Step 1. From the free box to closed 2-forms on a slab.** Rotate so that $`S`$ is horizontal. Let $`X=T_{L_1}\times T_{L_2}\times[0,N]`$ be the cell complex whose cubes are indexed by $`T_{L_1}\times T_{L_2}\times\{1,\dots,N\}`$, with $`\Lambda`$ embedded in $`X`$. Let $`P`$ be the set of plaquettes of $`X`$, including those in the bottom and the top plane, and

```math
\mathcal G=\{F\in U(1)^P: \text{the oriented sum of }F\text{ over the boundary of every cube is }0\},
```

a compact abelian group with Haar measure $`dF`$.

*Restriction to $`\Lambda`$.* On the box $`\Lambda`$ every closed 2-form is $`dA`$ for some link field $`A`$, because a box is contractible. So $`A\mapsto dA`$ is a surjective continuous homomorphism from $`U(1)^{E(\Lambda)}`$ to the closed forms on $`\Lambda`$, and it maps Haar measure to Haar measure. The restriction $`\mathcal G\to\{\text{closed forms on }\Lambda\}`$ is also surjective, since $`A`$ extends by $`0`$ to $`X`$. It also maps Haar measure to Haar measure. Therefore $`W_{\Lambda,b}(S)`$ is the expectation of $`\cos F(S)`$ under the measure on $`\mathcal G`$ with density proportional to $`\exp(\sum_pb_p\cos F_p)`$, where $`b_p=b`$ on the plaquettes of $`\Lambda`$ and $`b_p=0`$ on the others.

*Torus coordinates.* Fix a vertical column of $`X`$ and let $`\omega`$ be the integer cochain that is $`1`$ on the horizontal plaquettes of that column in all planes $`0,\dots,N`$ and $`0`$ on all other plaquettes. It is closed. The map $`U(1)^{E(X)}\times U(1)\to\mathcal G`$, $`(A,\varphi)\mapsto dA+\varphi\omega`$, is a homomorphism. It is surjective. Let $`F\in\mathcal G`$ and let $`\varphi`$ be its sum over the bottom torus. The second homology group of $`X`$ is generated by the bottom torus, so $`F-\varphi\omega`$ vanishes on every integral 2-cycle. Hence it factors through the boundary map on 2-chains, and the resulting homomorphism on the 1-boundaries extends to all 1-chains because $`U(1)`$ is divisible. That extension is a link field $`A`$ with $`dA=F-\varphi\omega`$. So Haar measure on $`\mathcal G`$ is the image of Haar measure on a torus, and every $`F_p`$ and $`F(S)`$ is an integer combination of the torus angles.

By (Q1) the expectation of $`\cos F(S)`$ is non-negative and does not decrease when all $`b_p`$ are raised to $`b`$. With $`\langle\cdot\rangle_X`$ for the measure with $`b_p=b`$ on all of $`P`$,

```math
0\le W_{\Lambda,b}(S)\le\langle\cos F(S)\rangle_X. \tag{1}
```

**Step 2. Integer heights.** The characters of $`U(1)^P`$ are indexed by $`n\in\mathbb{Z}^P`$. $`\mathcal G`$ is the common kernel of the characters $`\partial c`$, $`c`$ a cube. So a character $`n`$ is trivial on $`\mathcal G`$ exactly when $`n`$ is in the group generated by the $`\partial c`$, that is $`n=\partial h`$ with $`h\in\mathbb{Z}^{\text{cubes}}`$. The map $`h\mapsto\partial h`$ is injective, since the bottom plaquettes read off the lowest layer of $`h`$, and then one goes up layer by layer. Expand each $`e^{b\cos F_p}`$ in its Fourier series. The coefficients are positive and summable, so sums and integrals can be exchanged. With $`h=0`$ outside $`X`$ and $`w(-n)=w(n)`$,

```math
\langle\cos F(S)\rangle_X=\frac{Z_S}{Z_\emptyset},\qquad Z_S=\sum_h\prod_{p}w\bigl((\partial h)_p-1_S(p)\bigr). \tag{2}
```

Here $`(\partial h)_p`$ is the difference of the heights on the two sides of $`p`$. For a horizontal plaquette we orient it as (height above) minus (height below). So heights live on $`T_{L_1}\times T_{L_2}\times\{1,\dots,N\}`$, they are $`0`$ in the layers $`0`$ and $`N+1`$, and $`S`$ is a set of vertical bonds at one level $`j`$, between layers $`j`$ and $`j+1`$, $`0\le j\le N`$. The two sums converge because each vertical chain contributes at most $`(\sum_nw(n))^{N+1}`$ and the lateral factors are at most $`I_0(b)`$.

**Step 3. Spreading the seam.** *Claim:* with $`F`$ the set of all $`L_1L_2`$ vertical bonds at level $`j`$,

```math
\frac{Z_S}{Z_\emptyset}\le\Bigl(\frac{Z_F}{Z_\emptyset}\Bigr)^{|S|/(L_1L_2)}. \tag{3}
```

Cut the slab into the $`L_1`$ slices with fixed first coordinate $`i`$. Let $`\eta_i\in\mathcal H=\mathbb{Z}^{T_{L_2}\times\{1,\dots,N\}}`$ be the heights in slice $`i`$. Let $`g(\eta)\gt 0`$ be the product of all weights of bonds inside the slice, without seam, including the bonds to the layers $`0`$ and $`N+1`$. Let $`f_i(\eta)\gt 0`$ be the product over the bonds of $`S`$ in slice $`i`$ of $`w(\cdot-1)/w(\cdot)`$. Let $`\mathcal W`$ be the operator on $`\ell^2(\mathcal H)`$ with kernel $`\prod_yw(\eta_y-\eta'_y)`$. It is a convolution operator. In Fourier space it is multiplication by $`\prod_ye^{b\cos\theta_y}\gt 0`$, so $`\mathcal W`$ is bounded and positive. Put $`A_i=\mathcal W^{1/2}gf_i\mathcal W^{1/2}`$. This is a positive operator with trace $`\sum_\eta g(\eta)f_i(\eta)w(0)^{L_2N}\lt \infty`$. Hence $`Z_S=\operatorname{Tr}\prod_i(gf_i\mathcal W)=\operatorname{Tr}(A_1\cdots A_{L_1})`$. Hölder's inequality for the Schatten norms gives

```math
Z_S\le\prod_{i=1}^{L_1}\bigl(\operatorname{Tr}A_i^{L_1}\bigr)^{1/L_1}=\prod_{i=1}^{L_1}\bigl(Z_{T_{L_1}\times P_i}\bigr)^{1/L_1},
```

where $`P_i\subseteq T_{L_2}`$ is the set of second coordinates of the bonds of $`S`$ in slice $`i`$. Now cut the slab with seam $`T_{L_1}\times P_i`$ into the $`L_2`$ slices with fixed second coordinate. The same argument gives $`Z_{T_{L_1}\times P_i}\le Z_F^{|P_i|/L_2}Z_\emptyset^{1-|P_i|/L_2}`$. Multiply over $`i`$ and use $`\sum_i|P_i|=|S|`$. This is (3).

**Step 4. The full seam is a step in the boundary height.** In $`Z_F`$ substitute $`h\to h+1`$ in all layers above level $`j`$. All lateral weights are unchanged, the seam disappears, and the top layer $`N+1`$ now has height $`-1`$. Reflect $`h\to-h`$. So $`Z_F=Z^{0,1}`$ and $`Z_\emptyset=Z^{0,0}`$, where $`Z^{0,t}`$ is the height partition function with height $`0`$ in layer $`0`$ and $`t`$ in layer $`N+1`$.

**Step 5. Signs around one half.** *Claim:*

```math
\frac{Z^{0,1}}{Z^{0,0}}\le\frac{Z^{+-}_{L_1,L_2,N}(\kappa(b))}{Z^{++}_{L_1,L_2,N}(\kappa(b))}. \tag{4}
```

Write $`h_x-\frac12=s_xa_x`$ with $`s_x=\pm1`$ and $`a_x\in\{\frac12,\frac32,\frac52,\dots\}`$. This is a bijection, since $`h_x-\frac12`$ is never zero. The boundary heights $`0`$ and $`1`$ both have $`a=\frac12`$, with signs $`-`$ and $`+`$. For a bond $`xy`$ the height difference has modulus $`|a_x-a_y|`$ if $`s_x=s_y`$ and $`a_x+a_y`$ if $`s_x\neq s_y`$. So its weight is

```math
\bigl(w(a_x-a_y)w(a_x+a_y)\bigr)^{1/2}\exp(J_{xy}s_xs_y),\qquad J_{xy}=J(a_x,a_y)=\tfrac12\log\frac{w(a_x-a_y)}{w(a_x+a_y)}.
```

Summing over the signs first, with $`\Pi(a)\gt 0`$ the product of the prefactors,

```math
Z^{0,1}=\sum_a\Pi(a)Z^{-+}_{J(a)},\qquad Z^{0,0}=\sum_a\Pi(a)Z^{--}_{J(a)}. \tag{5}
```

By global spin flip these are $`Z^{+-}_{J(a)}`$ and $`Z^{++}_{J(a)}`$. Lemma 4 below gives $`J(a_x,a_y)\ge\kappa(b)`$ for all bonds. By Lemma 2, $`Z^{+-}_{J(a)}\le\rho\,Z^{++}_{J(a)}`$ for every $`a`$, with $`\rho`$ the right side of (4). Insert this in (5).

**Lemma 4.** $`J(a,a')\ge\kappa(b)`$ for all $`a,a'\in\{\frac12,\frac32,\dots\}`$, with equality for $`a=a'=\frac12`$.

*Proof.* The sequence $`w`$ is log-concave: $`w(n)^2\ge w(n-1)w(n+1)`$. Indeed $`e^{b\cos\theta}=\exp(\frac b2e^{i\theta})\exp(\frac b2e^{-i\theta})`$, so $`w`$ is the convolution of the sequences $`(b/2)^n/n!`$ on $`n\ge0`$ and its reflection, both log-concave without gaps, and convolution preserves log-concavity. As $`w`$ is also even and positive, $`w(n)/w(n+1)`$ is non-decreasing in $`n`$, and $`w`$ is non-increasing on $`n\ge0`$. Let $`a\ge a'`$, $`d=a-a'\ge0`$. Then $`a+a'=d+2a'`$ with $`2a'\ge1`$ an integer, so

```math
\frac{w(a-a')}{w(a+a')}\ge\frac{w(d)}{w(d+1)}\ge\frac{w(0)}{w(1)}=e^{2\kappa(b)}.\qquad∎
```

(1), (2), (3), Step 4 and (4) prove the first inequality of Theorem 1.

*Relation to earlier work.* The same formula for the couplings, with $`|h-a|`$ for an integer $`a`$ in place of $`|h-\frac12|`$, is Lemma 3.5 of Rivera Ferraiuoli and Nissim, On height functions and 3D U(1) lattice gauge theory (MIT SPUR 2024). At an integer centre a height can sit at the centre, and then its couplings are $`0`$. Section 4.1 of that paper names this as a reason why domination by one fixed Ising-type model seems unlikely. At the centre $`\frac12`$ no height sits at the centre, no coupling vanishes, and Lemma 4 gives the uniform bound.

**Lemma 5.** $`\tau_N(K)`$ is non-increasing in $`N`$, and $`\tau_N(K)\ge0`$.

*Proof.* In the slab with $`N+1`$ layers let the bonds between layer $`N+1`$ and the fixed layer $`N+2`$ have coupling $`J\ge K`$. By Lemma 2 the ratio $`Z^{+-}/Z^{++}`$ does not increase in $`J`$. As $`J\to\infty`$, after dividing numerator and denominator by the same factor $`e^{JL_1L_2}`$, the layer $`N+1`$ becomes fixed to the boundary value and the ratio tends to that of the slab with $`N`$ layers, because the lateral bonds in the frozen layer cancel. So the ratio for $`N`$ is at most the ratio for $`N+1`$. The ratio is at most $`1`$, again by Lemma 2 with all couplings lowered to $`0`$. ∎

*End of the proof of Theorem 1.* For fixed large $`N`$ let $`L_1=L_2\to\infty`$ along a sequence that realises the limsup. Then $`W_{\Lambda,b}(S)\le e^{-\tau_N(\kappa(b))|S|}\le e^{-\tau(\kappa(b))|S|}`$. ∎

**Lemma 7 (the tension is the usual one).** For even $`\ell,N`$ let $`r(\ell,N)=Z^{\pm}/Z^+`$ for the box $`\{1,\dots,\ell\}^2\times\{1,\dots,N\}`$ at coupling $`K\gt 0`$, where in $`Z^+`$ all outside neighbours are $`+1`$, and in $`Z^\pm`$ the outside neighbours at heights $`\le N/2`$ are $`+1`$ and those at heights $`\gt N/2`$ are $`-1`$. Then $`\lim_{N\to\infty}r(\ell,N)=:r(\ell,\infty)`$ exists and $`\lim_{\ell\to\infty}-\ell^{-2}\log r(\ell,\infty)=\tau(K)`$. The left side is (8.12) of arXiv:2509.02850 with coupling $`K`$, up to a global spin flip.

*Proof.* (a) Lemma 2 and its proof also hold for fields: if in the system with boundary $`+`$ a field $`h\ge0`$ is raised at a site and in the other system the field $`\varepsilon h`$ with $`\varepsilon=\pm1`$, the ratio of the partition functions does not increase, because the derivative of its logarithm is $`\varepsilon\langle s\rangle_B-\langle s\rangle_A\le0`$. So freezing spins to the signs $`\varepsilon`$ in $`Z^\pm`$ and to $`+1`$ in $`Z^+`$ lowers the ratio.

(b) Take the box with $`N+2`$ layers and freeze its lowest and its highest layer to the sign of their outside neighbours. All bonds inside these layers and from them to the outside have the same energy in both systems and cancel. The ratio becomes $`r(\ell,N)`$. By (a) $`r(\ell,N)\le r(\ell,N+2)\le1`$. So $`r(\ell,\infty)`$ exists and $`r(\ell,N)\le r(\ell,\infty)`$.

(c) For fixed $`N`$ the change from step sides to periodic sides alters $`\log Z`$ by $`O(KN\ell)`$. So $`\limsup_\ell-\ell^{-2}\log r(\ell,N)\le\tau_N(K)`$, and with (b) $`\limsup_\ell-\ell^{-2}\log r(\ell,\infty)\le\tau_N(K)`$ for every even $`N`$. Let $`N\to\infty`$: the limsup is at most $`\tau(K)`$.

(d) Take the periodic slab with $`L_1=L_2=L`$ and even $`N`$. Let $`M=\lfloor L/(\ell+1)\rfloor`$. Choose $`M^2`$ disjoint squares of side $`\ell`$ in $`T_L\times T_L`$, no two of them adjacent, and freeze all $`n_w=L^2-M^2\ell^2`$ columns outside the squares, to $`+1`$ in $`Z^{++}`$, and to $`+1`$ at heights $`\le N/2`$ and $`-1`$ above in $`Z^{+-}`$. Every frozen column has exactly one bond that is satisfied in the first system and not in the second, and all other bonds between frozen or fixed spins are satisfied in both. With (a), $`Z^{+-}/Z^{++}\ge r(\ell,N)^{M^2}e^{-2Kn_w}`$. Divide by $`L^2`$ and let $`L\to\infty`$:

```math
\tau_N(K)\le-\frac{\log r(\ell,N)}{(\ell+1)^2}+\frac{4K}{\ell+1}.
```

Let $`N\to\infty`$ and then $`\ell\to\infty`$. So $`\tau(K)\le\liminf_\ell-\ell^{-2}\log r(\ell,\infty)`$. With (c) the lemma follows. ∎

**Remark (other actions).** Steps 2 to 5 use only that $`w`$ is even, positive, summable, log-concave, and has a non-negative Fourier transform. So they hold for the Villain weight $`w(n)=e^{-n^2/(2\beta_V)}`$, with $`\kappa=1/(4\beta_V)`$.

## 4. Proof of Theorem 2

**Step 6. The derivative bound.** Fix $`N`$ and $`\kappa=\kappa(b)`$. Let $`Q=\{1,\dots,L_1\}\times\{1,\dots,L_2\}\times\{1,\dots,N\}`$. System A: all outside neighbours of $`Q`$ are $`+1`$. System B: layer $`0`$ is $`+1`$, layer $`N+1`$ is $`-1`$, and there are no bonds through the four side faces. Both have coupling $`u`$. Going from the periodic slab with $`+-`$ boundary to B removes $`(L_1+L_2)N`$ bonds. Going from the periodic slab with $`++`$ boundary to A removes the same number and adds $`2(L_1+L_2)N`$ boundary bonds. Each such change alters $`\log Z`$ by at most $`u`$. So

```math
\log\frac{Z^{+-}_{L_1,L_2,N}(\kappa)}{Z^{++}_{L_1,L_2,N}(\kappa)}\le4(L_1+L_2)N\kappa-D(\kappa),\qquad D(u)=\log\frac{Z_A(u)}{Z_B(u)}. \tag{6}
```

$`D(0)=0`$, since both partition functions are $`2^{|Q|}`$ at $`u=0`$. $`D'(u)`$ is the sum over bonds of the energy in A minus the energy in B. The bonds through the side faces give $`\langle s_x\rangle_A\ge0`$, and the lateral bonds inside $`Q`$ give $`\ge0`$ by Lemma 1(a). Consider a vertical column. Write $`\alpha_z=\langle s_z\rangle_A`$ and $`\langle s_z\rangle_B=r_z\alpha_z`$, with $`\alpha_0=\alpha_{N+1}=1`$, $`r_0=1`$, $`r_{N+1}=-1`$. For $`u\gt 0`$ all $`\alpha_z`$ are positive. Lemma 1(b), which is an equality for the two end bonds, gives for the bond between $`z`$ and $`z+1`$ a contribution of at least $`\alpha_z\alpha_{z+1}|r_z-r_{z+1}|`$. By Lemma 3, $`\alpha_z\ge m^*(u)`$. So the column contributes at least $`m^*(u)^2\sum_{z=0}^N|r_z-r_{z+1}|\ge2m^*(u)^2`$. There are $`L_1L_2`$ columns, hence

```math
D(\kappa)\ge2L_1L_2\int_0^\kappa m^*(u)^2du. \tag{7}
```

**Step 7. The integral.** Let $`\kappa\gt K_c`$. By (Q2),

```math
2\int_{K_c}^\kappa m^*(u)^2du\ge2\int_{K_c}^\kappa\Bigl(1-\frac{K_c^2}{u^2}\Bigr)du=2\Bigl(\kappa-2K_c+\frac{K_c^2}{\kappa}\Bigr)=\frac{2(\kappa-K_c)^2}{\kappa}=s(b).
```

With Theorem 1, (6) and (7), $`W_{\Lambda,b}(S)\le\exp\bigl(-|S|\,[s(b)-4N\kappa(L_1+L_2)/(L_1L_2)]\bigr)`$. The left side does not depend on $`L_1,L_2`$. Let $`L_1=L_2\to\infty`$ with $`N`$ fixed. This gives $`W_{\Lambda,b}(S)\le e^{-s(b)|S|}`$.

**The range of $`b`$.** $`I_0'=I_1`$ and $`I_1(b)/I_0(b)`$ is the mean of $`\cos\theta`$ under the density proportional to $`e^{b\cos\theta}`$. Its derivative in $`b`$ is the variance of $`\cos\theta`$, which is positive. It tends to $`0`$ as $`b\to0`$ and to $`1`$ as $`b\to\infty`$. So $`\kappa`$ is strictly decreasing from $`\infty`$ to $`0`$, $`b_*`$ is unique, and $`\kappa(b)\gt K_c`$ exactly for $`b\lt b_*`$.

**Replacing $`K_c`$ by $`K_1`$.** For fixed $`\kappa`$ the function $`c\mapsto2(\kappa-c)^2/\kappa`$ is decreasing on $`0\lt c\lt \kappa`$. So any upper bound for $`K_c`$ below $`\kappa(b)`$ may be used.

**Lemma 6.** $`K_c\le K_1:=\frac12\,(2\pi)^{-3}\int_{[-\pi,\pi]^3}\frac{dk}{3-\cos k_1-\cos k_2-\cos k_3}`$.

*Proof.* This is the infrared bound of Fröhlich, Simon and Spencer. The proof is written out to fix the constant. Let $`T`$ be the torus $`(\mathbb{Z}/L)^3`$, $`L\ge4`$ even, with coupling $`K`$. For real numbers $`\ell=(\ell_e)`$ on the oriented bonds put $`Z(\ell)=\sum_s\exp(-\frac K2\sum_{e=xy}(s_x-s_y+\ell_e)^2)`$.

*Gaussian domination: $`Z(\ell)\le Z(0)`$.* $`Z`$ is continuous and tends to $`0`$ as $`|\ell|\to\infty`$, since the spins are bounded. So it has a maximiser. Take one with the largest number of bonds with $`\ell_e=0`$. Suppose $`\ell_e\ne0`$ for some bond $`e`$. Cut the torus by the pair of planes orthogonal to $`e`$ that bisects $`e`$ and the opposite bonds. For every crossing bond use $`e^{-\frac K2(\alpha-\beta)^2}=\int\gamma(dt)e^{it\alpha}e^{-it\beta}`$ with a centred Gaussian probability measure $`\gamma`$, where $`\alpha=s_x+\ell_e`$ and $`\beta=s_y`$. This writes $`Z(\ell)=\int\gamma^{\otimes}(dt)\,\mathcal A(t)\overline{\mathcal B(t)}`$ with $`\mathcal A`$ and $`\mathcal B`$ depending on the two halves. The factors $`e^{it\ell_e}`$ have modulus one. By Cauchy-Schwarz $`Z(\ell)^2\le Z(\ell^{(1)})Z(\ell^{(2)})`$, where $`\ell^{(1)}`$ and $`\ell^{(2)}`$ are the reflections of $`\ell`$ from one half to the other, with $`\ell=0`$ on all crossing bonds. (The orientation of a reflected bond is reflected too, so $`(s_x-s_y+\ell)^2`$ goes to the same form.) Both are then maximisers. If $`c_0`$ of the $`c`$ crossing bonds and $`n_1,n_2`$ bonds in the two halves had $`\ell=0`$, the two new configurations have $`c+2n_1`$ and $`c+2n_2`$ zeros. Their mean is $`c+n_1+n_2\gt c_0+n_1+n_2`$, because $`c_0\lt c`$. This contradicts the choice of $`\ell`$. So the maximiser is $`\ell=0`$.

*Infrared bound.* Expand $`Z(\varepsilon\ell)\le Z(0)`$ to second order in $`\varepsilon`$. The first order vanishes by the symmetry $`s\to-s`$, and the second order gives $`K\langle(\sum_e(s_x-s_y)\ell_e)^2\rangle\le\sum_e\ell_e^2`$. The same holds for complex $`\ell`$ with moduli. Take $`\ell_e=v_x-v_y`$ with $`v_x=e^{ik\cdot x}`$, $`k\ne0`$, and $`E(k)=2\sum_i(1-\cos k_i)`$. Then $`\sum_e(s_x-s_y)\ell_e=E(k)\sum_xs_xv_x`$ and $`\sum_e|\ell_e|^2=E(k)L^3`$. So $`\hat c(k):=L^{-3}\langle|\sum_xs_xe^{ik\cdot x}|^2\rangle\le\frac1{K\,E(k)}`$.

*Long-range order.* By Parseval $`L^{-3}\sum_k\hat c(k)=1`$, so

```math
\Bigl\langle\Bigl(L^{-3}\sum_xs_x\Bigr)^2\Bigr\rangle=L^{-3}\hat c(0)\ge1-\frac1{K}L^{-3}\sum_{k\ne0}\frac1{E(k)}\longrightarrow1-\frac{K_1}K\qquad(L\to\infty).
```

The sums converge to the integral, for the following reason. Since $`1-\cos u\ge2u^2/\pi^2`$ on $`[-\pi,\pi]`$, $`1/E(k)\le\frac{\pi^2}{4|k|^2}`$. Fix $`0\lt \delta\lt 1`$. On $`|k|\ge\delta`$ the function $`1/E`$ is bounded and continuous, so there the Riemann sums converge. The part of the sum with $`0\lt |k|\lt \delta`$ is small uniformly in $`L`$. Write $`k=2\pi n/L`$ with $`n\in\mathbb{Z}^3`$. There are at most $`26j^2`$ points $`n`$ with $`\max_i|n_i|=j`$, and $`|n|\ge j`$ for them, so $`\sum_{0\lt |n|\lt R}|n|^{-2}\le26R`$. With $`R=\delta L/(2\pi)`$ this part is at most $`L^{-3}\frac{L^2}{16}\cdot26\frac{\delta L}{2\pi}\lt \delta`$. The integral over $`|k|\lt \delta`$ is at most $`(2\pi)^{-3}\frac{\pi^2}4\cdot4\pi\delta=\delta/8`$. Let $`L\to\infty`$ and then $`\delta\to0`$. On the other hand take $`x,y`$ with disjoint boxes of radius $`r`$ around them that do not touch. Lemma 1(a), with infinite fields on all spins outside the two boxes, gives $`\langle s_xs_y\rangle_T\le\langle s_0\rangle^+_{r}\langle s_0\rangle^+_{r}`$, where $`\langle\cdot\rangle^+_r`$ is the box of radius $`r`$ with plus boundary. The remaining pairs are a fraction $`O(r^3/L^3)`$. So $`1-K_1/K\le(\langle s_0\rangle_r^+)^2`$, and $`r\to\infty`$ gives $`m^*(K)^2\ge1-K_1/K`$. This is positive for $`K\gt K_1`$, so $`K_c\le K_1`$. ∎

By (Q4) and interval arithmetic $`0.25273100\lt K_1\lt 0.25273101`$, and $`\kappa(1.5290)\gt K_1\gt \kappa(1.5291)`$ (`verify.py`, claim 2). So the certified form covers $`0\lt b\le1.5290`$. With the Monte Carlo value $`K_c=0.221654626(5)`$ of arXiv:1806.03558, $`1.7003\lt b_*\lt 1.7004`$ (claim 3). ∎

## 5. Proof of Theorem 3, and the known bound on the other side

**Lemma 8.** Let $`K\gt \frac12\log(1+\sqrt2)`$. For $`N\ge1`$ let $`Z^{++}_{2D},Z^{+-}_{2D}`$ be the partition functions of the strip $`T_{L}\times\{1,\dots,N\}`$ with fixed layers $`0`$ and $`N+1`$, as before. Then $`t_N:=\lim_{L\to\infty}-\frac1L\log(Z^{+-}_{2D}/Z^{++}_{2D})`$ exists and $`t_N\ge2K-\log\coth K`$.

*Proof.* *Duality.* Let $`K'\lt \frac12\log(1+\sqrt2)`$ be given by $`\tanh K'=e^{-2K}`$. Let $`G^*`$ be the graph $`T_L\times\{0,\dots,N\}`$ whose sites are the faces between the columns and layers $`0,\dots,N+1`$ of the strip. The set of bonds with unequal spins is, as a set of dual bonds, an even subgraph of $`G^*`$, and this is a bijection from the spin configurations with top sign $`+`$ or $`-`$ to all even subgraphs. The top sign is $`+`$ if the subgraph crosses a vertical cut of $`G^*`$ an even number of times, and $`-`$ if odd. By the high-temperature expansion on $`G^*`$ (free at the rows $`0`$ and $`N`$),

```math
\frac{Z^{+-}_{2D}}{Z^{++}_{2D}}=\frac{Z^*_{p}-Z^*_{a}}{Z^*_{p}+Z^*_{a}},
```

where $`Z^*_p`$ and $`Z^*_a`$ are the Ising partition functions at coupling $`K'`$ on $`G^*`$ with periodic and with antiperiodic boundary conditions around $`T_L`$. Let $`T=D^{1/2}\bigl(e^{K's\cdot s'}\bigr)D^{1/2}`$ be the transfer matrix in the direction of $`T_L`$ on $`\{\pm1\}^{N+1}`$, with $`D`$ the diagonal matrix of the bonds inside a column. It is positive definite and commutes with the global flip $`\Pi`$. $`Z^*_p=\operatorname{Tr}T^L`$ and $`Z^*_a=\operatorname{Tr}\Pi T^L`$. So the ratio is $`\operatorname{Tr}_{odd}T^L/\operatorname{Tr}_{even}T^L`$, and $`t_N=\log(\lambda_e/\lambda_o)`$ with $`\lambda_e,\lambda_o`$ the largest eigenvalues of $`T`$ on even and odd functions.

*The gap.* Let $`\Psi`$ be the Perron vector of $`T`$. It is positive and even, with eigenvalue $`\lambda_e`$. Let $`\Phi`$ be a normalised odd eigenvector for $`\lambda_o`$. The functions $`s_A\Psi`$, $`s_A=\prod_{y\in A}s_y`$ with $`|A|`$ odd, span all odd functions, so $`c=\langle\Phi,s_A\Psi\rangle\ne0`$ for some such $`A`$. In the infinite strip with rows $`0,\dots,N`$ and free boundary the correlation of $`s_A`$ in column $`0`$ with $`s_A`$ in column $`x`$ is therefore at least $`c^2(\lambda_o/\lambda_e)^x`$. In the random-cluster representation this correlation is the probability that every cluster contains an even number of the $`2|A|`$ points. As $`|A|`$ is odd, some cluster then contains points of both columns. So the correlation is at most the sum over $`y,z\in A`$ of $`\langle s_{(0,y)}s_{(x,z)}\rangle`$. By Lemma 1(a) each term is at most its value $`g`$ in the plane. There $`g^2=\langle s_{(0,y)}s_{(x,z)}\rangle\langle s_{(x,z)}s_{(2x,y)}\rangle\le\langle s_{(0,y)}s_{(2x,y)}\rangle=:f(2x)`$, by reflection in the column $`x`$ and the second Griffiths inequality $`\langle s_Bs_{B'}\rangle\ge\langle s_B\rangle\langle s_{B'}\rangle`$. The same inequality gives $`f(n+n')\ge f(n)f(n')`$, so $`f(n)\le e^{-\mu(K')n}`$ by (Q3). Hence $`c^2(\lambda_o/\lambda_e)^x\le(N+1)^2e^{-\mu(K')x}`$ for all $`x`$, and $`t_N\ge\mu(K')`$.

*The value.* Put $`t=\tanh K`$. Then $`\sinh2K'=1/\sinh2K=(1-t^2)/(2t)`$ and

```math
\cosh\mu(K')=\frac{4t^2+(1-t^2)^2-2t(1-t^2)}{2t(1-t^2)}=\frac{t^2(1+t)^2+(1-t)^2}{2t(1-t^2)}=\cosh\log\frac{t(1+t)}{1-t}.
```

As $`\frac{1+t}{1-t}=e^{2K}`$, and $`e^{2K}\tanh K\gt 1`$ for $`K\gt \frac12\log(1+\sqrt2)`$, $`\mu(K')=2K+\log\tanh K=2K-\log\coth K`$. ∎

*Proof of Theorem 3.* In the slab of Theorem 1 lower to $`0`$ the coupling of all bonds in direction 1. By Lemma 2 the ratio $`Z^{+-}/Z^{++}`$ does not decrease, and it becomes the $`L_1`$-th power of the ratio of the strip $`T_{L_2}\times\{1,\dots,N\}`$. So $`W_{\Lambda,b}(S)\le(Z^{+-}_{2D}/Z^{++}_{2D})^{|S|/L_2}`$. Let $`L_2\to\infty`$ with $`N`$ fixed and use Lemma 8 at $`K=\kappa(b)`$. The rate $`2\kappa-\log\coth\kappa`$ is increasing in $`\kappa`$ and vanishes at $`\kappa=\frac12\log(1+\sqrt2)`$. As a function of $`b`$ its sign changes between $`0.9116`$ and $`0.9117`$ (claim 5). ∎

**The known bound on the other side** (issue #7343, Theorem 2, item 2). By (Q1), applied on the free box with its link angles, $`W_{\Lambda,b}(S)`$ does not increase when the couplings of all plaquettes outside $`S`$ are lowered to $`0`$. The map from link fields to $`(\theta_p)_{p\in S}`$ is a surjective homomorphism onto $`U(1)^S`$: order the plaquettes of $`S`$ lexicographically, then each plaquette has a link that no earlier plaquette contains. So under the remaining measure the $`\theta_p`$, $`p\in S`$, are independent with density proportional to $`e^{b\cos\theta}`$, and the expectation of $`\cos\theta_S`$ is $`(I_1/I_0)^{|S|}=e^{-2\kappa(b)|S|}`$.

Together with Theorems 2 and 3 the string tension $`\sigma(b)=\liminf-\frac1{RT}\log W`$ lies between $`\max(s,s_2)`$ and $`2\kappa`$ where the lower ends apply. As $`b\to0`$, $`2\kappa-s_2=\log\coth\kappa\to0`$.

## 6. Proof of Proposition 4

Put $`r=I_1/I_0`$ and $`t=\tanh(b/2)`$. From $`I_0'=I_1`$ and $`I_1'=I_0-I_1/b`$, $`r'=1-r^2-r/b`$. Also $`t'=(1-t^2)/2`$. The series are $`r=\frac b2-\frac{b^3}{16}+O(b^5)`$ and $`t=\frac b2-\frac{b^3}{24}+O(b^5)`$, so $`t\gt r`$ for small $`b\gt 0`$. Suppose $`t=r`$ at some first $`b\gt 0`$. There $`t'-r'\le0`$. But at such a point

```math
t'-r'=\frac tb-\frac{1-t^2}2=\frac{\tanh(b/2)}b-\frac1{2\cosh^2(b/2)}=\frac{\sinh b-b}{2b\cosh^2(b/2)}\gt 0,
```

a contradiction. So $`r\lt t`$ for all $`b\gt 0`$, and $`e^{-2\operatorname{artanh}(e^{-b})}=\tanh(b/2)`$ gives the statement on the couplings. ∎

For comparison: the dual weights of $`\mathbb{Z}_4`$ with the Wilson action are proportional to $`(1,t,t^2,t)`$, and the argument of Step 5 with heights modulo 4 then has the constant coupling $`\operatorname{artanh}(e^{-b})`$. This is the known equivalence of the $`\mathbb{Z}_4`$ model with two Ising models. It would give an area law for $`b\lt 1.5229`$ with the Monte Carlo $`K_c`$ (claim 4), against $`b\lt 1.7003`$ here.

## 7. Proof of Corollary 5

The comparison is due to Fröhlich (1979). Proposition 9.1 of arXiv:2611.38488 states it with the constants $`2n`$ and $`2n\beta`$, and its proof, which quotes an inequality of Messager, Miracle-Sole and Pfister (1978), gives $`n`$ and $`n\beta`$. To depend on no quoted statement we prove the version used here, with the same duplicate angles as in that proof.

**Lemma 9 (phases and smaller couplings lower a loop).** Let $`A`$ run over a finite family of integer vectors in $`\mathbb{Z}^m`$, let $`0\le J'_A\le J_A`$, let $`\psi_A`$ and $`\alpha`$ be real, and let $`B\in\mathbb{Z}^m`$. Let $`\langle\cdot\rangle_J`$ and $`\langle\cdot\rangle_{J',\psi}`$ be the probability measures on the torus $`(\mathbb{R}/2\pi\mathbb{Z})^m`$ with densities proportional to $`\exp(\sum_AJ_A\cos(A\cdot\phi))`$ and $`\exp(\sum_AJ'_A\cos(A\cdot\phi'-\psi_A))`$. Then $`\langle\cos(B\cdot\phi'-\alpha)\rangle_{J',\psi}\le\langle\cos(B\cdot\phi)\rangle_J`$.

*Proof.* The difference of the right and the left side is a positive multiple of

```math
\int\!\!\int\bigl[\cos(B\cdot\phi)-\cos(B\cdot\phi'-\alpha)\bigr]\exp\Bigl(\sum_AJ_A\cos(A\cdot\phi)+J'_A\cos(A\cdot\phi'-\psi_A)\Bigr)d\phi\,d\phi'.
```

The map $`(\Phi,\Phi')\mapsto(\phi,\phi')=(\Phi-\Phi',\Phi+\Phi')`$ is a continuous homomorphism of the torus of dimension $`2m`$ into itself. It is onto, because $`\Phi=\frac12(\phi+\phi')`$, $`\Phi'=\frac12(\phi'-\phi)`$ solves the equations for any real representatives. So it maps Haar measure to Haar measure, and we may integrate over $`(\Phi,\Phi')`$ instead. In these variables

```math
\cos(B\cdot\phi)-\cos(B\cdot\phi'-\alpha)=2\sin(B\cdot\Phi-\tfrac\alpha2)\sin(B\cdot\Phi'-\tfrac\alpha2),
```

```math
\cos(A\cdot\phi)+\cos(A\cdot\phi'-\psi_A)=2\cos(A\cdot\Phi-\tfrac{\psi_A}2)\cos(A\cdot\Phi'-\tfrac{\psi_A}2),
```

```math
\cos(A\cdot\phi)=\cos(A\cdot\Phi)\cos(A\cdot\Phi')+\sin(A\cdot\Phi)\sin(A\cdot\Phi').
```

Write the exponent as $`\sum_AJ'_A[\cos(A\cdot\phi)+\cos(A\cdot\phi'-\psi_A)]+(J_A-J'_A)\cos(A\cdot\phi)`$. Every term is a sum of products $`f(\Phi)f(\Phi')`$ with real continuous $`f`$ on the torus and non-negative coefficients. This class is closed under sums and products, so the uniformly convergent power series of the exponential, multiplied by the first factor, is a sum of such products too. Each of them has the integral $`(\int f)^2\ge0`$. ∎

*Proof of Corollary 5.* Let $`\xi_e=e^{i\phi_e}`$ be independent uniform phases on the links of $`\Lambda`$, and let $`U`$ have independent Haar links on $`G`$. Since $`\xi_eI\in G`$, the links $`\xi_eU_e`$ are again independent Haar links. So $`\langle\operatorname{Tr}U_C\rangle_{G,\beta}`$ is the mean of $`e^{i\phi_C}\operatorname{Tr}U_C`$ under the joint law of $`(\phi,U)`$ with density proportional to $`\prod_p\exp(\beta\operatorname{Re}(e^{i\phi_p}\operatorname{Tr}U_p))`$, where $`\phi_p`$ and $`\phi_C`$ are the oriented sums of $`\phi`$ around $`p`$ and $`C`$. Choose $`\gamma`$ with $`|\langle\operatorname{Tr}U_C\rangle_{G,\beta}|=\langle\operatorname{Re}(e^{i\gamma}\operatorname{Tr}U_C)\rangle_{G,\beta}`$. Given $`U`$, the angles $`\phi`$ have the law of Lemma 9 with $`J'_p=\beta|\operatorname{Tr}U_p|\le n\beta`$ and $`\psi_p=-\arg\operatorname{Tr}U_p`$. The integrand is $`|\operatorname{Tr}U_C|\cos(\phi_C-\alpha)`$ with $`\alpha=-\gamma-\arg\operatorname{Tr}U_C`$. By Lemma 9 with $`J_p=n\beta`$, the conditional mean of the cosine is at most $`W_{\Lambda,n\beta}(C)`$, which is non-negative by (Q1). Since $`|\operatorname{Tr}U_C|\le n`$, the claim follows. Now insert Theorems 1 to 3. For $`n=2`$ the certified range $`n\beta\le1.5290`$ is $`\beta\le0.7645`$ (claim 6). ∎

## 8. What stays open

The method gives nothing for $`b\ge b_*`$, because the bound $`J\ge\kappa(b)`$ is used at its worst value $`a=a'=\frac12`$ on all bonds. The problem asks for every $`b\gt 0`$. For large $`b`$ this text adds nothing to the claimed theorem of arXiv:2611.38488, and it does not verify that theorem. The rate $`s(b)`$ vanishes at $`b_*`$ although the true tension is expected to stay positive.
