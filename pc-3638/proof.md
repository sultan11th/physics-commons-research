# Range-five integrable Hamiltonians on the blockade chain: full statement and proof

## 0. Setting

Sites carry $`n_i\in\{0,1\}`$, where $`n_i=1`$ is a down spin, and $`n_in_{i+1}=0`$ on a ring of $`N`$ sites. Write $`p_i=1-n_i`$. The 14 couplings of the total Hamiltonian are defined by

* diagonal part $`\sum_i (a\,n_i+b\,n_in_{i+2}+2c\,n_in_{i+3}+d\,n_in_{i+4}+e\,n_in_{i+2}n_{i+4})`$,
* flip of site $`i`$ with amplitude $`x+y(n_{i-2}+n_{i+2})+z(n_{i-3}+n_{i+3})+w\,n_{i-2}n_{i+2}`$,
* exchange $`10\leftrightarrow01`$ on $`i,i+1`$ with amplitude $`2t+u(n_{i-2}+n_{i+3})`$,
* $`100\leftrightarrow001`$ with amplitude $`r`$, $`000\leftrightarrow101`$ with amplitude $`s`$, $`010\leftrightarrow101`$ with amplitude $`v`$.

A move is present only if the initial and the final string are allowed. $`\mathcal N=\sum n_i`$.

**Theorem A (list).** For real couplings, up to an additive constant and a nonzero real factor, $`[Q_2,Q_3]=0`$ holds for some blockade compatible correction $`q`$ of range at most five exactly for the following rows. Couplings that are not listed vanish.

| row | couplings |
|---|---|
| 1 | $`a,b,c,d,e`$ free |
| 2 | $`x=1`$, $`a,b,c`$ free |
| 3 | $`x=-1,\ y=2,\ w=-4,\ b\ne0,\ a=1/b-b`$ |
| 4 | $`y=1,\ w=-2`$, $`a,b`$ free, $`2c=d=-a-b`$ |
| 5 | $`t=1`$, $`a,b`$ free |
| 6 | $`t=1,\ y\ne0,\ y^2\ne4,\ x=4/y-y,\ a=-x^2/2-8y/x,\ b=-2+(20y-y^3)/(2x),\ c=2y/x`$ |
| 7 | $`v=1,\ y=-\varphi,\ t=\pm\frac12\varphi^{-1/2},\ x=-1-y,\ w=1-y,\ s=2ty,\ a=2ty+4t,\ b=e=-2ty,\ d=4ty-2t`$, with $`\varphi=(1+\sqrt5)/2`$ |
| 8 | $`r=1`$, $`a,b`$ free, $`2c=b`$ |
| 9 | $`r=1,\ y\ne0,\ b=2y^2,\ a=-2y^2-2`$ |
| 10 | $`u=1,\ t=-1/2`$, $`a,b`$ free |
| 11 | $`u=r=1,\ s=-1,\ v\ne0`$, $`x`$ free, $`2y=v-1/v,\ w=1/v,\ 4t=v^2-1,\ 2c=1,\ a=-v^2-2xy-3,\ b=3-x/v`$ |

This list was first published in issue #8786 of the Physics Commons. We derive it again with independent code.

**Theorem B (hierarchy).** Rows 1 and 3 to 11 have the full commuting hierarchy for all their parameters: for every length $`N\ge2w-2`$ there is a family of commuting transfer matrices $`t(u)`$ with finite auxiliary space. Here $`w`$ is the width of the window operator: $`w=3`$ for rows 3 and 11 and the golden line ($`N\geq4`$), $`w=4`$ for rows 5 and 6 ($`N\geq6`$), $`w=5`$ for rows 4, 7, 8, 9 and 10 ($`N\ge8`$). $`H`$ is a linear combination of its local charges and of diagonal charges that commute with the family, and the local charges have unbounded range. (For row 11, $`H`$ contains the third charge of the family, so this identification is stated for $`N\geq12`$, where Lemma 4 defines that charge. Row 1 is diagonal, and the statement is trivial there.) Row 2 has it if and only if $`c=0`$ and $`ab+b^2=1`$.

**Theorem C (absence).** Let $`H`$ be one of

* (i) $`H=\sum_i[\text{flip}_i+a n_i+b n_in_{i+2}+g n_in_{i+3}+d n_in_{i+4}+e n_in_{i+2}n_{i+4}]`$ with arbitrary real $`a,b,g,d,e`$, except the line $`g=d=e=0`$, $`ab+b^2=1`$,
* (ii) $`H=\sum_i[x\,\text{flip}_i+h\,(10\leftrightarrow01)_i+a n_i+b n_in_{i+2}+g n_in_{i+3}]`$ with $`h\ne0`$ and $`(x,g)\ne(0,0)`$.

If $`Q`$ is a translation invariant operator of range at most $`k`$ and $`[H,Q]=0`$ on one ring of length $`N\ge 2k+6`$, then $`Q=\alpha H+\beta`$, or $`Q=\alpha H+\beta+\gamma\mathcal N`$ when $`x=0`$ in (ii).

Theorem C covers row 2 away from its golden line ($`g=2c`$, $`d=e=0`$), and also every additional Hamiltonian that appears when the correction $`q`$ is allowed to violate the blockade before projection. These are the two spaces $`\{a,b,c,d,e,x\}`$ and $`\{a,b,c,x,t\}`$ found in the appendix of issue #8786. **Corollary.** With that wider reading of the question the verdict is the same: a Hamiltonian of the first space has a hierarchy only if $`x=0`$ or if it lies on the golden line. One of the second space with $`t\neq0`$ has a hierarchy only if $`x=c=0`$, which is row 5, and one with $`t=0`$ belongs to rows 1 and 2.

What rests on the program `verify.py` and what rests on the text: the polynomial identities (elimination, intertwiners, densities) are checked exactly by the program. The passage from them to all lengths (sections 2 and 3) and Theorem C for general $`k`$ (section 6) are proved in this text. The program checks Theorem C independently for $`k\le 9`$. The all-length commutation for row 6 is the theorem of issue #7878, which is cited.

## 1. Theorem A

**Words.** A word is a string over the letters `n` (occupied, unchanged), `.` (no condition), `+` (created), `-` (annihilated) and `p` (empty and unchanged). The letter `p` is used exactly on the unchanged neighbours of changed sites, the end letters are `n` or `p`, and no letter combination violates the blockade. A word stands for the sum of its translates. Every blockade compatible local operator is a unique combination of words: expand $`1-n`$ on every site that is not a neighbour of a change.

**Independence on a ring.** *Let $`N\ge2\ell`$. The translation sums of the words of length at most $`\ell`$ are linearly independent.* Proof. Let $`\sum_W c_WW=0`$ and take a word $`W`$ with a minimal number of letters `n` among those with $`c_W\neq0`$. Take the matrix element between the initial and the final configuration of one translate of $`W`$ in which every site not fixed by $`W`$ is empty. A translate of a word $`W'`$ contributes only if it has the same set $`C`$ of changed sites with the same signs and if its letters `n` sit on occupied unchanged sites of the configuration. So its occupied unchanged set is contained in that of $`W`$. By minimality it is equal. The set $`S`$ of changed and `n` sites lies in an arc of length at most $`\ell`$. So one gap of $`S`$ on the ring has at least $`N-\ell\geq\ell`$ sites and every other gap has at most $`\ell-2`$ sites. The site after the largest gap is the first site of the word, so $`S`$ determines the word and its position. Hence $`W'=W`$ with the same position and $`c_W=0`$, a contradiction. $`\square`$

So $`[Q_2,Q_3]=0`$ as a local identity is equivalent to the vanishing of all word coefficients. The correction can be taken real, skew under transposition and odd under reflection, because the boost part $`\sum_i\sum_{j=1}^4[h_i,h_{i+j}]`$ has these symmetries and one may project. There are five such words, with coefficients $`A,\dots,E`$. A change of the density by a telescoping term changes the boost part only by operators of range at most five. The program generates 442 polynomial equations in 19 variables. Give the couplings weight one and $`A,\dots,E`$ weight two. All equations are homogeneous of weight three.

**Sufficiency.** For each row the program inserts the couplings with symbolic parameters and solves the linear system for $`A,\dots,E`$ exactly.

**Necessity.** The polynomial $`(r-s)\,[2(r-s)t-su-v^2+z^2]`$ is in the rational row span. Suppose $`z\ne0`$ and set $`z=1`$. Either $`r=s`$ or the bracket vanishes. In both cases the constant 1 is a rational combination of products of the equations with monomials. The program replays the recorded row operations with rational numbers (`cert/zcert_rs.json`, `cert/zcert_br.json`). So $`z=0`$. Then the following branches are exhaustive, and in each one a Groebner basis over $`\mathbb Q`$ shows that the stated polynomials, or their squares, lie in the ideal.

1. $`u=1`$, $`v=0`$: $`x,y,w,r,s,c,d,e,2t+1`$. This is row 10.
2. $`u=1`$, $`v\neq0`$: $`s+1`$, $`r-1`$, $`wv-1`$, $`d`$, $`e`$, $`2c-1`$, $`4t-v^2+1`$, $`2y-v+w`$, $`a+v^2+2xy+3`$, $`b-3+xw`$. This is row 11.
3. $`u=0`$, $`r=1`$: $`v,w,s,t,x,d,e`$, $`b-2c-2y^2`$, $`y(b-2y^2)`$, $`y(a+2y^2+2)`$. These are rows 8 ($`y=0`$) and 9.
4. $`u=r=0`$, $`v=1`$: $`y^2+y-1`$, $`4t^2+y+1`$ and the linear relations of row 7. Reality of $`t`$ forces $`y=-\varphi`$.
5. $`u=r=v=0`$, $`s=1`$: the ideal is everything.
6. $`u=r=v=s=0`$, $`t=1`$: with $`R=xy+y^2-4`$ the polynomials $`w`$, $`d`$, $`yR`$, $`(x-y)R`$, $`cR`$, $`eR`$, $`y(cx-2y)`$, $`ye`$, $`y(2a+x^2+8c)`$, $`y(4b+8-20c+cy^2)`$. If $`R\neq0`$ then $`x=y=0`$ and $`c=e=0`$, which is row 5. If $`R=0`$ then $`y\ne0`$, $`x=4/y-y`$, and $`cx=2y`$ excludes $`x=0`$. This is row 6.
7. $`u=r=v=s=t=0`$, $`y=1`$: $`w+2`$, $`e`$, $`x(2x+1)`$, $`d-2c`$, $`xc`$, $`(2x+1)(a+b+d)`$, $`x(4b(a+b)-1)`$. For $`x=0`$ this is row 4. For $`x=-1/2`$ it is row 3 divided by 2.
8. $`u=r=v=s=t=y=0`$, $`w=1`$: the ideal is everything.
9. $`u=r=v=s=t=y=w=0`$, $`x=1`$: $`d`$, $`e`$. This is row 2. If also $`x=0`$, only diagonal terms are left, which is row 1. $`\square`$

## 2. From a local intertwiner to commuting transfer matrices

A *window operator* $`L`$ of width $`w`$ acts on allowed strings of $`w`$ sites and does not change the two end sites. $`L_j`$ is $`L`$ on the sites $`j,\dots,j+w-1`$. On the ring define

```math
t(u)=\text{the ordered product of all windows } L_1(u),L_2(u),\dots,L_N(u),
```

closed cyclically, where window 1 acts first. The precise meaning of the closure is a trace. When the windows pass along the chain, the state between two steps is described by the $`w-1`$ consecutive sites that are partly processed. A site is read when it is the last site of a window, and it is final when it is the first site of a window. So one step is a map with one input spin, one output spin and an auxiliary space spanned by allowed strings of length $`w-1`$, and $`t(u)`$ is the trace over the auxiliary space of the product of $`N`$ steps. If $`L(u_0)=1`$, then $`t(u_0)=1`$ in this labelling.

**Lemma 1.** *Let $`L(u)`$, $`L'(v)`$ be window operators of width $`w`$. Put $`\Lambda(u,v)=L_{1}(u)L'_{w-1}(v)`$, an operator on $`2w-2`$ sites in which $`L'`$ acts first on the last $`w`$ sites. Suppose there is an operator $`R`$ on allowed strings of $`2w-3`$ sites which fixes the two end sites, is invertible, and satisfies*

```math
R_{2..2w-2}\,\Lambda(u,v)=\Lambda'(v,u)\,R_{1..2w-3},\qquad \Lambda'(v,u)=L'_1(v)L_{w-1}(u).\tag{1}
```

*Then $`[t(u),t'(v)]=0`$ on every ring with $`N\ge 2w-2`$ sites.*

Proof. In $`t(u)t'(v)`$ the operator $`t'(v)`$ acts first. Let the windows of $`t'`$ run ahead of those of $`t`$ by $`w-2`$ sites. This order is allowed: the window of $`t`$ on the sites $`j,\dots,j+w-1`$ uses site $`j+w-1`$, which is the second site of the window $`j+w-2`$ of $`t'`$ and the first site of the window $`j+w-1`$ of $`t'`$. Later windows of $`t'`$ do not change site $`j+w-1`$, because it is their first site or lies to their left. So site $`j+w-1`$ is final for $`t'`$ once window $`j+w-2`$ of $`t'`$ has acted. Hence $`t(u)t'(v)`$ is a trace over allowed strings of length $`2w-3`$, namely the sites $`j+1,\dots,j+2w-3`$ that are partly processed after step $`j`$, of the product of the steps $`\Lambda_j=L_j(u)L'_{j+w-2}(v)`$. One step reads the last site of the $`2w-2`$ sites and writes the first one. $`R`$ on $`2w-3`$ sites fixes its end sites, so it commutes with reading a new site at the right end and with writing the finished site at the left end, and allowed strings stay allowed. So (1) says that conjugation by $`R`$ on the auxiliary space turns every step of $`t(u)t'(v)`$ into a step of $`t'(v)t(u)`$. The trace is invariant. $`\square`$

**Lemma 2.** *Suppose that $`L`$ depends rationally on $`u`$ and on further parameters, that (1) has a solution $`R`$ in the field of rational functions (or in a quadratic extension defined by the curve of the model), and that $`\det R\neq0`$ there. Then $`[t(u),t'(v)]=0`$ for all $`N\ge2w-2`$ and for all values of the arguments and parameters where $`L`$ is defined.*

Proof. Outside a proper algebraic subset $`R`$ is defined and invertible, and Lemma 1 applies. The matrix elements of $`[t(u),t'(v)]`$ are rational functions that vanish on a dense set, so they vanish wherever they are defined. $`\square`$

In particular no parameter value has to be excluded because of poles or zeros of $`R`$. One nonzero value of the determinant, also modulo a prime, proves $`\det R\ne0`$.

**Lemma 3 (gauge).** *If $`G(u)`$ is an invertible operator on $`w-1`$ sites that fixes its end sites, then $`\tilde L=G_{2..w}\,L\,G_{1..w-1}^{-1}`$ has the same transfer matrix.* Proof. $`G`$ acts on the auxiliary space, and it cancels between consecutive steps and in the trace. $`\square`$

## 3. Local charges and their range

Let $`L(\epsilon)=1+\sum_{m\ge1}\epsilon^mL^{(m)}`$ and $`\log t(\epsilon)=\sum_{n\ge1}\epsilon^nQ_n`$.

**Lemma 4.** *For $`N\geq w(n+1)`$ the operator $`Q_n`$ is a translation invariant sum of local terms of range at most $`n(w-2)+2`$, and $`Q_1`$ is the translation sum of $`L^{(1)}`$. If the $`t(\epsilon)`$ commute with each other, all $`Q_n`$ commute with each other and with $`t(\epsilon)`$.*

Proof. Give every window its own variable, $`L_j=1+\lambda_j\ell_j`$ with $`\ell_j=\ell_j(\epsilon)=O(\epsilon)`$. The coefficient of $`\epsilon^n`$ in $`\log t`$ comes from monomials $`\prod_{j\in S}\lambda_j`$ (with possible repetitions) with at most $`n`$ different windows in $`S`$. Since $`N\ge w(n+1)`$ there is a place on the ring that no window of $`S`$ covers, so the product is an ordinary ordered product. Windows $`j`$ and $`j'`$ with $`|j-j'|\geq w-1`$ commute, because they share at most one site, which is an end site of both, and end sites are only read. Suppose $`S=S_1\cup S_2`$ where all windows of $`S_1`$ commute with all windows of $`S_2`$. With the other variables set to zero the product factorises into two commuting factors, so its logarithm is a sum and contains no mixed monomial. So only connected $`S`$ contribute, in which consecutive windows are shifted by at most $`w-2`$. Such a set covers at most $`w+(n-1)(w-2)=n(w-2)+2`$ sites. $`\square`$

**Lemma 5 (longest words).** *Let $`s=w-2`$ and consider the windows $`1,1+s,\dots,1+(n-1)s`$, each used once with the operator $`\ell=L^{(1)}`$. Choose for each neighbouring pair which of the two windows acts first. In $`\log t`$ the product with this choice has the coefficient $`(-1)^{|R|}/n`$, where $`R`$ is the set of pairs in which the later window acts first.*

Proof. Windows at distance $`2s\geq w-1`$ commute if $`s\ge2`$, or $`w=3`$, where $`2s=2=w-1`$. So the product depends only on these choices. In $`\log t=\sum_m\frac{(-1)^{m-1}}m(t-1)^m`$ a term is a surjection $`f`$ from the $`n`$ windows to the $`m`$ factors, numbered from left to right. Inside one factor the earlier window acts first, and the leftmost factor acts last. So pair $`(i,i+1)`$ is in $`R`$ if and only if $`f(i)\lt f(i+1)`$. Let $`P(X)`$ be the number of maps $`f:\{1..n\}\to\{1..X\}`$ with $`f(i)\lt f(i+1)`$ on $`R`$ and $`f(i)\ge f(i+1)`$ off $`R`$. Then $`P(X)=\sum_m\sigma_m\binom Xm`$ with $`\sigma_m`$ the number of surjections, and $`\frac{d}{dX}\binom Xm|_{0}=(-1)^{m-1}/m`$. So the coefficient is $`P'(0)`$. Write each strict condition as $`1-[f(i)\geq f(i+1)]`$ and expand. If a pair carries no condition, the count is a product of two polynomials that both vanish at $`X=0`$, and its derivative at 0 is zero. So only the term with all conditions $`\ge`$ is left, with the sign $`(-1)^{|R|}`$. It counts weakly decreasing maps, $`\binom{X+n-1}{n}`$, and its derivative at 0 is $`(n-1)!/n!=1/n`$. $`\square`$

**Lemma 6 (unbounded range).** *For the families of rows 5, 6, 7, 8, 9, 10, for the golden line and for row 4 the range of $`Q_n`$ grows without bound. So infinitely many $`Q_n`$ are linearly independent.*

Proof. For the first families we give a word of the maximal length $`n(w-2)+2`$ with a nonzero coefficient. By Lemma 4 such a word needs each of the windows $`1,1+s,\dots`$ exactly once, and each with its first order term $`\ell`$. Interior sites of different windows of this set are disjoint, so the changes made by each window are fixed by the word.

* Rows 5 and 6 ($`w=4`$): `p(-+)^n p`. Rows 8 and 9, first family ($`w=5`$): `p(-p+)^n p`. Each window contributes its hop with coefficient 1. For rows 5, 8 and 9 this is read off from the operators in section 4. For row 6 the operator is the one of issue #7878 in the gauge in which $`L(0)=1`$. Its entry `0100>0010` is exactly $`u`$ (section 5). The blockade allows only one order: the particle further right must move first. So $`|R|=n-1`$ and the coefficient is $`(-1)^{n-1}/n`$.
* Golden line ($`w=3`$): `p+-+-..p` with $`n`$ alternating changes, amplitude 1 for each window. Row 7 ($`w=5`$): `p+-+-..p` with $`3n`$ alternating changes, where each window contributes `p+-+p` or `p-+-p` with amplitude $`\kappa_7=-\frac12\varphi^{-1/2}`$. At each contact a site must be emptied before its neighbour is filled, so exactly one order is possible. The pairs are alternately in $`R`$ and not in $`R`$. The coefficient is $`(-1)^{\lfloor n/2\rfloor}\kappa^n/n`$ with $`\kappa=1`$ or $`\kappa_7`$.
* Row 10 ($`w=5`$): `p(+-p)^n n`. Window $`j`$ moves a particle between the sites $`j+1`$ and $`j+2`$ with amplitude $`1-2n_{j+4}`$ (sum of the entries with values $`u`$ and $`-u`$ in section 4). Site $`j+4`$ is the first changed site of the next window. It is empty before and occupied after the move of the next window. So the amplitude is $`1`$ if window $`j`$ acts first and $`-1`$ otherwise. The last window contributes $`-2n`$ to the final letter `n`. The coefficient is $`-2\sum_R\frac{(-1)^{|R|}}n(-1)^{|R|}=-2^n/n`$.
* Row 4: consider a long Néel block `0101..0101` with a long empty region to its right, and the matrix element of $`\log t`$ between the block $`C_0`$ and the block $`C_n`$ that is longer by $`n`$ particles. At order $`\epsilon^n`$ each order creates one particle, because at least $`n`$ flips are needed and each flip costs at least one order. The operator $`\ell`$ creates a particle next to the empty region only if exactly one of the second neighbours is occupied, so the particles are created from the block outwards. The windows act from left to right, so $`t`$ has the matrix element $`\epsilon^m`$ from $`C_i`$ to $`C_{i+m}`$ at lowest order for each $`m\geq0`$. At this order $`\log t`$ has the generating function $`\log\sum_m X^m=\sum_n X^n/n`$. So the element is $`1/n\neq0`$ between configurations that differ on $`2n-1`$ consecutive sites. A local term of range smaller than $`2n-1`$ cannot connect them. $`\square`$

## 4. Closed operators and the hierarchy for rows 4, 5, 8, 9, 10

Notation: `in>out: value`. Strings are read from left to right, entries that are not listed are 1 on the diagonal and 0 off the diagonal.

* **Row 5** ($`w=4`$, $`D=b/2`$, $`g=1-Du+u^2`$). `0100>0010`: $`u`$, `0010>0100`: $`u/g`$, `0101>0101`: $`1/g`$.
* **Row 8** ($`w=5`$, $`D=b`$, $`g=1-Du+u^2`$). `01000>00010`: $`u`$, `00010>01000`: $`u/g`$, `10010>10010` and `01010>01010`: $`1/g`$.
* **Row 4** ($`w=5`$, $`D=a+b`$, $`g=1+Du+u^2`$, $`k=1/(1+Du)`$). `00010>01000`: $`u^2/g`$. `01010>01000`, `01010>00010`, `01000>01010`, `00010>01010`: $`u`$. `10010>10010`: $`1/g`$. `01010>01010`: $`g`$. `10001>10001`: $`(1+u^2)gk^2`$. `10101>10001`, `10001>10101`: $`-u(1+g)k^2`$. `10101>10101`: $`(g^2+u^2)k^2/g`$.
* **Row 10** ($`w=5`$). `00100>01000`, `01000>00100`, `00010>00100`, `00100>00010`: $`u`$. `10010>10100`, `10100>10010`, `00101>01001`, `01001>00101`: $`-u`$. `01000>00010`: $`u^2`$.
* **Row 9** ($`w=5`$, $`c_y=1+y^2`$), two families. $`t_-(u)`$: `01000>00010`: $`u`$, `00100>00100`: $`1/(1+c_yu)`$, `01010>00010`, `01000>01010`: $`yu/(1+c_yu)`$, `01010>01010`: $`(1+y^2u)/(1+c_yu)^2`$, `10101>10101`: $`1+c_yu`$. $`t_+(u)`$: `00010>01000`: $`u`$, `01010>01000`, `00010>01010`: $`yu(1-u)/(1+y^2u)`$, `00100>00100`: $`(1-u)/(1+y^2u)`$, `01010>01010`: $`(1-u)^2/(1+y^2u)`$, `10101>10101`: $`(1+y^2u)/(1-u)`$.

**Proposition 7.** *These families commute for all $`N\ge2w-2`$ and all parameters: $`[t(u),t(v)]=0`$ in rows 4, 5, 8, 10, and $`[t_\pm(u),t_\pm(v)]=[t_+(u),t_-(v)]=0`$ in row 9. At $`u=0`$ all operators are 1. The first charges are*

```math
Q_1^{(5)}=\tfrac12(H_5-a\mathcal N),\quad Q_1^{(8)}=H_8-a\mathcal N,\quad Q_1^{(4)}=H_4-a(\mathcal N-\mathcal N_2),\quad Q_1^{(10)}=-2(H_{10}-a\mathcal N-b\mathcal N_2),\quad Q_1^{(9,-)}+Q_1^{(9,+)}=H_9,
```

*with $`\mathcal N_2=\sum_in_in_{i+2}`$. The operator $`\mathcal N`$ commutes with $`t(u)`$ in rows 5, 8, 10, $`\mathcal N_2`$ commutes with it in row 10, and $`\mathcal N-\mathcal N_2`$ in row 4.*

Proof. The program solves (1) exactly over $`\mathbb Q(u,v,D)`$ for the seven pairs, verifies all equations, and finds a nonzero determinant. Lemma 2 gives the commutation. The first charges follow from $`L^{(1)}`$, expanded in words, by exact comparison. Each window preserves the number of particles in rows 5, 8, 10. For the other two charges $`q=\sum_iq_i`$ the program finds an operator $`F`$ on $`w+1`$ sites that fixes its end sites and satisfies $`F_{+1}L-LF=[q,L]`$, where $`L`$ acts on the $`w`$ middle sites of $`w+2`$ sites and $`q`$ is the part of the charge on these sites that can change. Summed over the steps of the transfer matrix the left side telescopes around the ring, so $`[q,t]=0`$. $`\square`$

Since $`H`$ is a combination of $`Q_1`$ and of charges that commute with the whole family, rows 4, 5, 8, 9 and 10 have the hierarchy for all $`a,b`$ and all $`y`$.

## 5. Rows 3, 6, 7, 11

**Golden line** ($`w=3`$, $`x=1`$, $`b\neq0`$, $`a=1/b-b`$). `000>010`: $`u`$, `010>000`: $`w`$, `001>001`: $`u/w`$, `101>101`: $`1+u/b`$, on the curve $`u-w-auw+uw^2+u^2w^2/b=0`$ with the branch $`w=u+O(u^2)`$ at $`u=0`$. This is the known off-critical golden chain (arXiv:2405.15848, Section 6.1). The program solves (1) over the field of rational functions on the product of two copies of the curve, for all $`b`$, with a nonzero determinant. $`L(0)=1`$ and $`Q_1=H`$.

**Row 3.** Let $`U=(-1)^{\sum_i(n_i+n_in_{i+2})}`$. A flip of site $`i`$ changes the exponent by $`1+n_{i-2}+n_{i+2}`$ modulo 2. So conjugation multiplies the flip by $`-(1-2n_{i-2})(1-2n_{i+2})=-1+2(n_{i-2}+n_{i+2})-4n_{i-2}n_{i+2}`$, which is the amplitude of row 3. The diagonal part is unchanged. So $`H_3=UH_{\rm golden}U`$ and $`U t(u)U`$ is the hierarchy. $`U`$ is a product of commuting diagonal gates of range at most three, so local charges stay local, their range changes by at most four, and linear independence is kept. (This step is in issue #8786.)

**Row 11.** Take the golden line with $`b_g=-1/v`$, so $`a_g=1/v-v=-2y`$, and let $`Q_1,Q_2,Q_3`$ be its first three charges, computed from Lemma 4. The program proves the identity, for all $`v\neq0`$ and all $`x`$,

```math
H_{11}=-3v\,Q_3+3(v^2-1)\,Q_2+\frac{2vx-v^4+8v^2-1}{2v}\,Q_1+\text{const}.
```

So $`H_{11}`$ belongs to the golden hierarchy for all real $`x`$ and $`v\ne0`$, and it commutes with all $`t(u)`$. That the third golden charge gives a range-five model is Eq. (191) of arXiv:2405.15848. The exact match with the full row, including the free $`x`$, is made here.

**Row 6.** Issue #7878 gives a closed window operator of width 4 for the double golden chain and proves commutation for all lengths when $`z(z^4-1)\neq0`$. With $`z=-y/2`$ and real $`y`$ this is exactly $`y\neq0`$, $`y^2\ne4`$. The program expands this operator at its regular point and finds $`Q_1=\frac12H_6+`$ const, for all $`y`$. As a test only, it also solves (1) at three random points modulo a prime.

The theorem of #7878 is used as follows. Its operator has the entries $`A(u,z)+B(u,z)\sqrt{D(u,z)}`$ with rational $`A,B`$ and

```math
D=\frac{(2uz^2-z^2+1)\,(uz^6-3uz^4-uz^2+u+z^4-z^2)\,(2u^2z^6-8u^2z^4-2u^2z^2-uz^6+5uz^4-3uz^2-u-z^4+z^2)}{z^4(z^2-1)^3},\qquad D(0,z)=1.
```

The full table is in `verify.py`, functions `tab6` and `disc6`. The branch $`\sqrt D=1`$ at $`u=0`$ gives $`L(0)=1`$. #7878 proves that this operator is a gauge transform of a product $`X_2(x-\pi/2)X_3(x)X_2(\pi/2)`$ of Andrews-Baxter-Forrester face operators for $`r=5`$. Commutation for all lengths follows there from the Yang-Baxter equation of the faces. We do not repeat that proof. So the verdict for row 6 depends on #7878, and no other row does.

**Row 7.** Put $`\theta=\sqrt\varphi`$, so $`\theta^4=\theta^2+1`$, and $`\kappa=\varphi^{-3}`$. Conjugation by $`(-1)^{\mathcal N}`$ changes the signs of $`x,y,w,v`$. It is applied throughout, so $`H_7'`$ has $`v=-1`$. Let $`e_1,e_2,e_3`$ act on a window of five sites as the Temperley–Lieb generators with loop value $`\varphi`$: $`e_i`$ vanishes if the neighbours of interior site $`i`$ differ, it is $`\varphi`$ if both are occupied, and if both are empty it is the $`2\times2`$ matrix with entries $`\omega_\alpha\omega_\beta`$, $`\omega_0=1`$, $`\omega_1=\theta^{-1}`$. The algebra generated by them on this space has dimension 13. The operator $`L(z)`$ is the element of this algebra that acts as $`U_1P(z)`$ on the interior strings between occupied ends and as $`U_2T(z)`$ on those between the ends $`1`$ and $`0`$, with

```math
P=\begin{pmatrix}0&2\varphi^{-1}(z+1)(z-\kappa)\\ z+\kappa&0\end{pmatrix},\quad T=\begin{pmatrix}\theta^3q&-2\theta\varphi^{-2}(z+1)(z-\kappa)&q\\ \tfrac12\theta\varphi^2q&0&0\\ -2\theta\varphi^{-1}(z-\kappa)&2\theta\varphi^{-1}(z+1)(z-\kappa)&q\end{pmatrix},\quad q=z^2-\kappa^2,
```

```math
U_1=\begin{pmatrix}-1&\theta\\ \theta&1\end{pmatrix},\quad U_2=\begin{pmatrix}\tfrac{3-\sqrt5}2\theta&1&\tfrac{1-\sqrt5}2\theta\\ \tfrac{1-\sqrt5}2&-\tfrac{1-\sqrt5}2\theta&1\\ 1&0&1\end{pmatrix}.
```

The rows and columns are the strings `10001`, `10101` for the first block and `10000`, `10100`, `10010` for the second. (These two blocks determine an element of the 13-dimensional algebra, which is the sum of matrix algebras of sizes 2 and 3.) $`L(z)`$ is quadratic in $`z`$.

**Proposition 8.** *$`[t(z),t(z')]=0`$ for all $`N\geq8`$. At $`z=1`$ there is a gauge $`G`$ on four sites with $`G_{2..5}L(1)G_{1..4}^{-1}=c`$, $`c=\varphi^2(1-\kappa^2)`$, and in this gauge the first charge of $`L(z)/c`$ at $`z=1`$ is $`\frac1{2\theta}H'_7+`$ const for $`t=+\frac1{2\theta}`$.*

Proof. The file `cert/R7.json` contains an operator $`R(z,z')`$ on seven sites that fixes its end sites. It has 312 nonzero entries, which are polynomials of degree at most 4 in $`z`$ and at most 5 in $`z'`$ with coefficients in $`\mathbb Q(\theta)`$. Both sides of (1) have degree at most $`4+2=6`$ in $`z`$ and at most $`5+2=7`$ in $`z'`$. The program checks (1) exactly in $`\mathbb Z[\theta]`$, after clearing denominators, at the 56 points $`z=2,\dots,8`$, $`z'=2,\dots,9`$. A polynomial of these degrees that vanishes on a $`7\times8`$ grid is zero, so (1) holds identically. $`R(2,3)`$ is invertible. Lemma 2 applies. The gauge at $`z=1`$ and the first charge are found by exact linear algebra in $`\mathbb Q(\theta)`$. $`\square`$

For $`t=-\frac1{2\theta}`$ note that $`s,a,b,e,d`$ change sign with $`t`$ while $`v,x,y,w`$ do not. So $`H_7(-t)=-(-1)^{\mathcal N}H_7(t)(-1)^{\mathcal N}`$, and the hierarchy of the first sign gives that of the second.

*Relation to face operators.* The window operator lies in the Temperley-Lieb algebra with loop value $`\varphi`$, and the generators are the known ones of the golden chain. So one can ask whether it is a gauge transform of a product of faces $`1+f\,e_i`$, as in row 6, for example $`X_2X_1X_3X_2`$. We do not know such a form, and we do not exclude it. A numerical search on a ring of 7 sites (`src/row7_composite_search.py`) looked for products of four or five faces with real coefficients whose transfer matrix commutes with $`H_7`$. It found two isolated nontrivial operators and no one-parameter family. The same search finds a family for row 6 at $`z^2=1/\varphi`$. This is evidence from random starts, not a proof, and nothing in this text depends on it.

Together with Proposition 7, Lemma 4 and Lemma 6 this proves the positive part of Theorem B. For row 11 and row 3 the unbounded range follows from the golden line.

## 6. Theorem C

### 6.1 Method and rules

Let $`Q`$ be a translation invariant operator of range at most $`k`$ on a ring with $`N\ge2k+6`$. Write $`Q=\sum_W q(W)\,W`$, a sum over words. If $`[H,Q]=0`$, all word coefficients $`E(W)`$ of $`[H,Q]`$ vanish (section 1, all words that occur have length at most $`k+3`$). We show that the *leading part*, the words of length $`k`$, vanishes unless $`k`$ is the range of $`H`$, where it is proportional to that of $`H`$. Subtracting $`\alpha H`$ and repeating the argument for smaller $`k`$ gives the theorem.

Write $`\bar s=-s`$ for a sign, and $`s=+1`$ for `+`. The following rules are complete.

**X, the flip.** Let $`w`$ be a word and $`j`$ a site.

* (X1) If $`j`$ and its neighbours are unchanged in $`w`$ and not `p`-forced at $`j`$, then $`[X_j,w]`$ is zero unless the letter at $`j`$ is `n`. If it is `n`, the result is $`\sum_{\tau=\pm}(-\tau)`$ times the word with change $`\tau`$ at $`j`$ and `p` on its neighbours. (Acting after $`w`$ removes the particle, acting before $`w`$ creates it.)
* (X2) If $`j`$ is an unchanged neighbour of a change $`s`$ and its other neighbour is unchanged or also has the change $`s`$, the result is $`\bar s`$ times the word with change $`\bar s`$ added at $`j`$ (and `p` at its other neighbour, which gives zero if that letter is `n`). If the two neighbours have opposite changes the result is zero.
* (X3) If $`j`$ has the change $`s`$ in $`w`$ and unchanged neighbours, the result is $`s\,(p_{j-1}p_{j+1}-2n_j)`$ times $`w`$ with the change removed. If a neighbour of $`j`$ is changed (then by $`\bar s`$), the result is $`s`$ times $`w`$ with the letter `p` at $`j`$. A `p` next to no other change is expanded as $`1-n`$.

**D, the diagonal part.** $`[n_S,w]=w\,(n_S^{\rm final}-n_S^{\rm initial})`$ for $`n_S=\prod_{i\in S}n_i`$. So a pair term with coupling $`\gamma`$ at distance $`\delta`$ adds a letter `n` at distance $`\delta`$ from a change $`s`$ with coefficient $`\gamma s`$, a pair of equal changes $`s`$ at distance $`\delta`$ gives $`\gamma s`$, and a pair of opposite changes gives zero.

**T, the hop** with amplitude $`h`$ (only in 6.5 and 6.6). $`T_j`$ acts on $`j,j+1`$ and needs $`j-1,j+2`$ empty. Used cases:

* (T1) From `n` as last letter: the hop to the right gives an ending `p s s̄ p` with coefficient $`-sh`$, two sites longer, where $`s`$ sits on the site of `n`. The hop to the left gives an ending `p s̄ s p` with $`s`$ on the site of `n`, coefficient $`-sh`$, one site longer.
* (T2) From an ending `s p`: an ending `s s̄ s p`, two sites longer, coefficient $`-sh`$. If the change $`s`$ is not next to an equal change on its left, moving it gives an ending `p s p` with the old site as `p`, one site longer.
* (T3) A pair $`\sigma\bar\sigma`$ on $`i,i+1`$ is removed. With unchanged neighbours the result is $`h\sigma(n_{i+1}-n_i-n_{i-1}n_{i+1}+n_in_{i+2})`$. If site $`i-1`$ has the change $`\bar\sigma`$ and $`i+2`$ is unchanged, the result is $`-h\,n_{i+1}`$ for $`\sigma=-`$ and $`+h\,n_{i+1}`$ for $`\sigma=+`$.

All rules have mirror images. For left endings the coefficients of X and D are the same. In (T1) and (T2) the sign $`s`$ is again the sign on the site of `n`, or of the change that was already there. Transposition exchanges `+` and `-`.

*Proof of the rules.* Each follows by writing the two orders of the product. For example (X2): after $`w`$ the site next to $`j`$ must be empty, so $`s=-`$ and $`X_j`$ creates, coefficient $`+1`$ with $`\bar s=+`$. Before $`w`$ it must be empty, so $`s=+`$ and $`X_j`$ annihilates what $`w`$ needs empty, coefficient $`-1`$ with $`\bar s=-`$. (T3), last case, $`\sigma=-`$: the change at $`i-1`$ is `+`, after $`w`$ the site $`i-1`$ is occupied, so $`T`$ after $`w`$ gives zero. $`T`$ before $`w`$ moves a particle from $`i+1`$ to $`i`$, then $`w`$ moves it back, coefficient $`-1`$ on $`n_{i+1}`$. The others are identical in form. The program compares the word rules with matrices on a ring of 11 sites. $`\square`$

A contribution of $`w`$ to $`E(W)`$ is called *from the right* if the operator acts at the right end and extends the word there, and *from the left* in the mirror case. $`W`$ longer than $`k`$ only gets such contributions.

**Two remarks used below.** (R1) A word $`W`$ can receive a contribution from a longer word $`w`$ only by (X3) or (T3) at an end, when the removed changes leave the constant 1. Then $`w`$ begins or ends with `p` followed by a change. (R2) (X3) can also produce a letter `n` at the first or last site of $`W`$, again from a word $`w`$ that has a change next to this end and `p` as end letter.

### 6.2 Case I: $`H=X+a\sum n_i+b\sum n_in_{i+2}`$

$`k=1,2,3`$: for $`k=1`$ the word `n` gives $`E(\texttt{p}\tau\texttt{p})=-\tau q(\texttt n)`$. There is no word of length 2. For $`k=3`$ the word `np+p` of length 4 gets $`b\,q(\texttt{p+p})-q(\texttt{n.n})`$, up to the common sign, and `p+-p` gives $`q(\texttt{p+p})=q(\texttt{p-p})`$. So the leading part is a multiple of that of $`H`$.

Let $`k\ge4`$ and let $`W`$ have length $`k+1`$. Contributions from the right exist in exactly three cases, each with one source:

* A: $`W`$ ends `p τ p`, source ends `n` (on the site of $`\tau`$), coefficient $`-\tau`$.
* B: $`W`$ ends `s s̄ p`, source ends `s p`, coefficient $`\bar s`$.
* C: $`W`$ ends `s p n`, source ends `s p`, coefficient $`bs`$.

The mirror cases hold on the left. If $`W`$ starts `n.`, there is no source on the left.

*Good words.* Call a word good if consecutive changes have distance 1 or 2, there is no inner letter `n`, and the ends are `p`$`s`$ or `np`$`s`$ on the left and the mirror image on the right. **Claim: $`q(w)=0`$ if $`w`$ of length $`k`$ is not good.** Extend $`w`$ on the right by A or B, coefficient $`\pm1`$. Then $`q(w)`$ is $`\pm1`$ or $`\pm b`$ times $`q(w')`$, where $`w'`$ is obtained from $`W`$ on the left, or it is zero if there is no left source. $`w'`$ is $`w`$ without its first site, with one more site on the right, and with the first change replaced by `n` in case A. Repeat. A gap of length at least three after the first change, or an inner `n`, or a start `n.`, reaches the left end and produces a word that starts `n.`. Then the next step gives zero.

*Values.* Fix a sign $`\sigma`$ and put $`c_i=\sigma(-1)^i`$. For a set $`S\subset\{2,\dots,k-1\}`$ without neighbours let $`w_\sigma(S)`$ be the word with change $`c_i`$ at every $`i\in\{2..k-1\}\setminus S`$ and `p` at $`S`$. Its first letter is `n` if $`2\in S`$ and `p` otherwise, and similarly at the right end. Let $`\nu`$ be the number of end letters `n`, $`\eta=(-1)^k`$, and $`A_\sigma=q(w_\sigma(\emptyset))`$. Then

```math
A_{-\sigma}=-\eta A_\sigma,\qquad q(w_\sigma(S))=b^{|S|}(-1)^{\nu}A_\sigma.\tag{2}
```

Proof. Extend $`w_\sigma(S)`$ on the right by the change $`c_k`$. The right coefficient is $`c_k=\eta\sigma`$ if $`k-1\notin S`$ (case B) and $`-\eta\sigma`$ if $`k-1\in S`$ (case A). The left source is $`w_{-\sigma}(S-1)`$, restricted to the positions from 2 on. Its coefficient is $`c_2=\sigma`$ if $`2,3\notin S`$, $`-\sigma`$ if $`3\in S`$, and $`bc_3=-b\sigma`$ if $`2\in S`$. For $`S=\emptyset`$ this gives the first formula. For general $`S`$ the four equations are $`q(w_{-\sigma}(S-1))=-\eta q(w_\sigma(S))`$, with an additional factor $`-1`$ when an end letter `n` appears on the left or disappears on the right, and $`q(w_\sigma(S))=\eta b\,q(w_{-\sigma}(S-1))`$ when $`2\in S`$. They are consistent with (2), and after at most $`k`$ steps $`S`$ is empty. So (2) follows by induction. $`\square`$

*Length $`k`$.* Fix a sign $`s`$. For $`2\le j\le k-1`$ let $`W_j=w_{\sigma_j}(\{j\})`$ with $`\sigma_j=s(-1)^{j+1}`$, so that the changes next to the separator $`j`$ are equal to $`s`$. Let $`y_j`$ denote $`q`$ of the word of length $`k-1`$ with the pattern $`\sigma_j`$ and the single separator $`j`$, for $`2\le j\le k-2`$, and $`a_\sigma`$ that of the word of length $`k-1`$ with pattern $`\sigma`$ and no separator. Contributions of words of length $`k-1`$ to $`E(W_j)`$:

* from the right: $`-\eta\sigma_jy_j`$ for $`j\le k-3`$, $`+\eta\sigma_jy_j`$ for $`j=k-2`$, and $`b\,\eta\sigma_j\,a_{\sigma_j}=bs\,a_{\eta s}`$ for $`j=k-1`$,
* from the left: $`\sigma_jy_{j-1}`$ for $`j\ge4`$, $`-\sigma_jy_{j-1}`$ for $`j=3`$, and $`bs\,a_s`$ for $`j=2`$.

(The word on the left has the pattern $`-\sigma_j=\sigma_{j-1}`$.) Take the multipliers $`\theta_2=1`$, $`\theta_j=\eta(-\eta)^{j-3}`$ for $`3\le j\le k-2`$, $`\theta_{k-1}=-\eta`$. For $`k=4`$ these are $`\theta_2=1,\theta_3=-\eta`$. Then all $`y_j`$ cancel in $`\sum_j\theta_jE(W_j)`$: with $`\sigma_{j+1}=-\sigma_j`$ the conditions are $`\theta_3=\eta\theta_2`$ (or $`\theta_3=-\eta\theta_2`$ if $`k=4`$), $`\theta_{j+1}=-\eta\theta_j`$ for $`3\le j\le k-3`$, and $`\theta_{k-1}=\eta\theta_{k-2}`$ for $`k\geq5`$. The rest is $`bs(a_s-\eta a_{\eta s})`$. It is zero for even $`k`$. For odd $`k`$ it is $`bs(a_s+a_{-s})`$, and it is cancelled by $`-bE(w_s(\emptyset))`$, because $`E(w_s(\emptyset))=s(a_s+a_{-s})+`$ (leading words).

Contributions of the leading words to $`E(W_j)`$. By the claim only good words count.

* The separator is filled with $`\bar s`$: (X2) between two equal changes for $`3\le j\le k-2`$ gives $`-sA_{\sigma_j}`$. For $`j=2`$ the source is $`w_{\sigma_2}(\emptyset)`$, (X3) removes its first change $`-s`$ and gives $`+s`$ times the letter `n` at site 1. For $`j=k-1`$ the same. By (2) all three cases contribute $`-s\eta A_s`$ to $`\theta_jE(W_j)`$, since $`\theta_jA_{\sigma_j}=\eta A_s`$ for $`3\le j\le k-2`$ and $`-\eta A_s`$ for $`j=2,k-1`$.
* The source has one more separator $`i`$, and (X2) adds $`c_i`$ between two equal changes. This gives $`c_i\,b\,q(W_j)`$ for each change $`i`$ of $`W_j`$ whose two neighbours are changed.
* D on $`W_j`$ itself gives $`\Delta q(W_j)`$ with $`\Delta=a\sum c_i+b\sum c_i`$, where the second sum is over pairs $`(i,i+2)`$ of changed sites and over the pair of the end letter `n` with its second neighbour.

Also $`\theta_jq(W_j)=b\eta A_s`$ in all cases. So $`\theta_jE(W_j)`$ has the leading part $`\eta A_s\{-s+b^2(\Sigma_1+\Sigma_2)+ab\,\Sigma_3\}`$. The separator cuts the changes into blocks of lengths $`\ell=j-2`$ and $`\ell'=k-1-j`$. In each block the signs alternate, and the change next to the separator is $`s`$. A block of odd length has the sum $`s`$, one of even length 0. For $`\ell\ge2`$ the inner changes of a block sum to $`-s`$ (odd) or $`0`$ (even), and the pairs inside a block sum to $`+s`$ (odd) or $`0`$. For $`\ell\le1`$ both are 0. The pair across the separator, or the pair with the end letter `n`, gives $`s`$. So $`\Sigma_1+\Sigma_2=s`$ and $`\Sigma_3=s(\ell\bmod2)+s(\ell'\bmod2)`$. The sum over the $`k-2`$ values of $`j`$ of $`\Sigma_3`$ is $`2s\lfloor(k-2)/2\rfloor`$. For even $`k`$ this is $`s(k-2)`$. For odd $`k`$ it is $`s(k-3)`$, and $`-bE(w_s(\emptyset))`$ adds $`-b\,A_s(as)=\eta A_s\,ab\,s`$, because in the single block of odd length $`k-2`$ the $`b`$ terms cancel. Altogether

```math
0=\sum_j\theta_jE(W_j)-[k\text{ odd}]\,bE(w_s(\emptyset))=\eta s\,(k-2)\,(ab+b^2-1)\,A_s.\tag{3}
```

So $`A_s=0`$ and all leading words vanish unless $`ab+b^2=1`$. $`\square`$

### 6.3 Case II: reach $`r=3`$ or $`r=4`$

Let $`r=4`$ if $`d\neq0`$, with $`\alpha=d`$, $`\beta=g`$, and let $`r=3`$ if $`d=e=0`$, $`g\ne0`$, with $`\alpha=g`$, $`\beta=b`$. Put $`\rho=\beta/\alpha`$. Couplings at distance less than $`r-1`$, and $`e`$, stay arbitrary. Gaps: a *link* is the string between two changes at distance $`r`$ with no `n`, that is `pp` for $`r=3`$ and `p.p` for $`r=4`$. For $`r=4`$ the string `pnp` is called an n-link and has the weight $`\alpha(n)=e`$, while a link has the weight $`\alpha`$. D denotes the string of $`r-2`$ letters `.`. A *chain* $`(s_1,\dots,s_m)`$ is the word `p` $`s_1`$ link $`s_2`$ … $`s_m`$ `p` of length $`r(m-1)+3`$.

**Step 1, length $`k+r-1`$.** A word $`W`$ of this length has a source on the right only if D adds the last `n` at distance $`r`$ from the last change of the source. (Shorter couplings and X extend by less.) So let $`w`$ of length $`k`$ end with `τp`, and let $`W=w\,\mathrm D\,`$`n`. The right coefficient is $`\alpha\tau`$. A left source exists only if $`w`$ starts `n D p s` or, for $`r=4`$, `n.np s`. So

```math
q(w)=0\ \text{ if a change is next to an end of }w,\text{ except for }F(c)=q(\texttt nDc),\ G(c)=q(cD\texttt n)\tag{4}
```

and their versions with an n-link. Here $`c`$ is a word that starts `p` $`s_1`$ and ends $`s_m`$ `p`, and $`s_mF(c)+s_1G(c)=0`$. With an n-link in place of D the values get the factor $`e/\alpha`$.

**Step 2, length $`k+1`$.** Let $`c`$ be as in $`G(c)`$, and replace the last `n` by a change $`\tau`$. The word $`W`$ starts `p` $`s_1`$ and ends `p τ p`. Contributions: from the right (X1) $`-\tau G(c)`$. From the left, (X2) has a source that starts and ends with `p`, which is zero by (4). (X1) has a source that starts with `n` on the site of $`s_1`$ and ends `τp`. By (4) it is nonzero only if the next change $`s_2`$ has distance $`r`$ from $`s_1`$, and it is $`F(c')`$ with $`c'=(s_2,\dots,\tau)`$, coefficient $`-s_1`$. So $`G(c)=-\tau s_1F(c')=s_1s_2G(c')`$. Iterating, $`c`$ must be a chain (links or n-links). The appended signs are free, so for a chain with links

```math
G(c)=s_1C,\qquad F(c)=-s_mC,\tag{5}
```

with one constant $`C`$, and $`k=rm+2`$ with $`m\ge1`$. (If $`c`$ contains n-links, each step of the iteration moves one of them to the front, where it leaves with the factor $`e/\alpha`$, and appends a link. So these values are multiples of $`C`$. They do not enter the equations of Step 3, because the words $`W`$ used there have no inner `n` and no change in the middle of a link.) For all other $`k`$ we have $`C=0`$ and $`F=G=0`$.

**Step 3, the case $`k=rm+2`$.** All leading words with a change next to an end are given by (5). They have exactly $`m`$ changes at distances $`r`$. We call a word with one more change, or with other distances, *defect*, and all $`F,G`$ of defect words are zero. We use only words $`W`$ with at least one end of the form `p`$`s`$. Then sources that are leading words have such an end too, and (5) lists them all. X changes the number of changes by one. So if $`W`$ has $`m+1`$ changes, the only leading sources are those with one change less that form a chain.

(a) Let $`c'`$ be a chain with $`m`$ elements and last sign $`\tau'`$. In `n`$`\,.^{r-3}\,c'\,`$D`n`, of length $`k+r-2`$, the right source is `n`$`.^{r-3}c'`$ with $`\alpha\tau'`$, and the left source is $`c'`$D`n` with $`\beta s_1`$. So

```math
q_{k-1}(\texttt n.^{r-3}c')=-\rho\tau'C,\qquad q_{k-1}(c'.^{r-3}\texttt n)=\rho s_1C.\tag{6}
```

Subscripts give the length of the words.

(b) In `n`D`p`$`s_1\dots s_m\bar s_m`$`p`, of length $`k+1`$, D from the left gives $`\alpha s_1A'`$ with $`A'=q_{k-r+2}(\texttt p s_1\dots s_m\bar s_m\texttt p)`$. From the right (X2) gives $`\bar s_mF(c)=C`$. So $`A'=-s_1C/\alpha`$.

(c) *The word* $`\omega`$. Let $`m\geq2`$ and let $`\omega(s_1..s_{m-1})=q_{k-1}(\texttt nD\texttt p s_1\dots s_{m-1}\bar s_{m-1}\texttt p.^{r-3}\texttt n)`$. Take $`W=\texttt p s_1\dots s_m\bar s_m\texttt p.^{r-3}\texttt n`$, of length $`k`$. Its contributions are: (X2) adds $`\bar s_m`$ to $`c`$D`n`, $`-s_mG(c)`$. (X1) from the left replaces `n` by $`s_1`$, $`-s_1\omega(s_2..s_m)`$. D adds the last `n`, at distance $`r`$ from $`s_m`$ and $`r-1`$ from $`\bar s_m`$, $`(\alpha-\beta)s_mA'`$. So

```math
\omega(s_2..s_m)=-(2-\rho)\,s_mC.\tag{7}
```

(d) *Defects.* For $`1\le i\le m-1`$ let $`c_i`$ be the chain $`c`$ with $`\bar s_i`$ inserted directly after $`s_i`$. This is possible inside a link since $`r\ge3`$. Let $`A(c_i)=q_{k-r+1}(c_i)`$. For $`1\le i\le m-2`$ let $`B_i(s_1..s_{m-1})=q_{k-1}(\texttt nDx\,D\texttt n)`$, where $`x`$ is the chain $`(s_1..s_{m-1})`$ with $`\bar s_i`$ inserted after $`s_i`$, and let $`B_{m-1}=\omega`$.
 * $`W=\texttt nDc_i`$ (length $`k`$). Contributions: D from the left $`\alpha s_1A(c_i)`$. (X1) from the right $`-s_mB_i(s_1..s_{m-1})`$. (X2) adds $`\bar s_i`$ to $`\texttt nDc`$, $`-s_iF(c)=s_is_mC`$. Removing $`s_i`$ instead of $`\bar s_i`$ from $`W`$ gives no chain. So $`\alpha s_1s_mA(c_i)=B_i(s_1..s_{m-1})-s_iC`$ for $`1\le i\le m-1`$.
 * $`W=c_iD\texttt n`$, $`i\geq2`$. In the same way $`\alpha s_mA(c_i)-s_1B_{i-1}(s_2..s_m)-s_is_1C=0`$, so $`\alpha s_1s_mA(c_i)=B_{i-1}(s_2..s_m)+s_iC`$.
 * $`W=c_1D\texttt n`$. From the left (X2) adds $`s_1`$ in front of $`\bar s_1`$, $`s_1H_1`$ with $`H_1=q_{k-1}(\texttt p\bar s_1\,.\,.\,.)`$, where $`\bar s_1`$ has distance $`r-1`$ from $`s_2`$ and the word ends $`s_m\texttt pD\texttt n`$ (the letters at its start are `p`$`\bar s_1`$`p`). So $`\alpha s_mA(c_1)+s_1H_1-C=0`$.
 * To get $`H_1`$ replace its last `n` by $`\tau`$. This $`W`$ has length $`k`$, starts and ends with `p`, and has $`m+1`$ changes. No leading word contributes, because a leading source would start or end with `p` next to a change and by (4) would need `n` at the other end. Contributions: $`-\tau H_1`$ from the right, and from the left (X1) $`-\bar s_1q_{k-1}(\texttt n.^{r-3}(s_2..s_m,\tau))=-s_1\rho\tau C`$ by (6). So $`H_1=-s_1\rho C`$.

The first and third items give $`B_1=s_1C(2+\rho)`$. The first and second give $`B_{i-1}(s_2..s_m)=B_i(s_1..s_{m-1})-2s_iC`$ for $`2\le i\le m-1`$. Take all signs $`+`$. Then $`B_{m-1}=(2+\rho)C+2(m-2)C`$, while (7) gives $`B_{m-1}=-(2-\rho)C`$. The difference is

```math
2mC=0.\tag{8}
```

For $`m=1`$ take $`W=\texttt p s\bar s\texttt p.^{r-3}\texttt n`$ of length $`k`$. (X2) adds $`\bar s`$: $`\bar sG=-C`$. (X2) from the left adds $`s`$: $`s\,q_{k-1}(\texttt p\bar s\texttt p.^{r-3}\texttt n)=-\rho C`$ by (6). D gives $`(\alpha-\beta)sA'=-(1-\rho)C`$. The sum is $`-2C=0`$. So $`C=0`$ for all $`m\ge1`$, and all words in (4) vanish for every $`k`$.

**Step 4, words with `n` at both ends.** Now $`F=G=0`$. Let $`q(w)`$, $`w=\texttt ny\texttt n`$, have length $`k`$. Replace the last `n` by $`\tau`$. $`W`$ has length $`k+1`$, it starts with `n` and ends `τp`. From the right: $`-\tau q(w)`$. From the left: only D. If the first change $`s`$ of $`W`$ has distance $`\delta`$ from the first site, the source is $`W`$ without its first `n`, or also without the letter `n` at site 3 for the $`e`$ term.

 Zero facts. $`q_{k-1}(\texttt p s\dots\tau'\texttt p)=0`$ and $`q_{k-1}(\texttt{np}s\dots\tau'\texttt p)=0`$ for $`r=4`$: extend by D`n` to the length $`k+2`$. The right coefficient is $`\alpha\tau'`$. A left source would have length $`k+1`$. Also $`q_{k-1}(\texttt{n.p}s\dots\tau'\texttt p)=0`$ for $`r=4`$, because after the same extension the left source is a $`G`$ word. Define $`A_2(c')=q_{k-r+2}(c')`$ for words $`c'`$ that start and end with `p` next to a change.

 So $`\delta=2`$ gives $`b\,q_k(\texttt p\dots\texttt p)=0`$. $`\delta=3`$, $`r=4`$ gives $`\beta q_{k-1}(\texttt p..\texttt p)=0`$. $`\delta=r`$ gives $`\alpha sA_2`$, or $`esA_2`$ if site 3 is `n` ($`r=4`$), and in this last case also $`(d+e)s\,q_{k-1}(\texttt{np}s\dots)=0`$. Larger $`\delta`$ gives nothing. Hence $`q(\texttt ny\texttt n)=0`$ unless $`w`$ starts with `n`D followed by `p`$`s`$ (or by $`\tau`$ itself), and

```math
\tau\,q(\texttt nDc\,D\texttt n)=\alpha s_1A_2(c\oplus\tau),\tag{9}
```

where $`c\oplus\tau`$ is $`c`$ with a link and $`\tau`$ appended. If $`w`$ has no change, then $`\tau`$ is the first change and $`\delta=k-1`$, so $`q(w)=0`$ for $`k\gt r+1`$. For $`k=r+1`$ (9) reads $`q(\texttt nD\texttt n)=\alpha A_2(\texttt p\tau\texttt p)`$, and $`q(\texttt{n.n.n})=eA_2(\texttt p\tau\texttt p)`$ for $`r=4`$. This is a multiple of the leading part of $`H`$. For $`k\le r`$ all leading words vanish.

 Let $`k\gt r+1`$. For $`W=c'D\texttt n`$ of length $`k+1`$, D from the right gives $`\alpha\tau'A_2(c')`$ and (X1) from the left $`-s_1q(\texttt n\dots\texttt n)`$, where `n` is on the site of $`s_1`$. (X2) from the left has a $`G`$ word as source. So $`A_2(c')=\alpha^{-1}s_1\tau'\,q(\texttt nDc''D\texttt n)`$ if $`c'=(s_1)\oplus c''`$, and zero if the second change is not at distance $`r`$. With (9), $`q(\texttt nD(s_1,\dots,s_m)D\texttt n)=q(\texttt nD(s_2,\dots,s_m,\tau)D\texttt n)`$. Iterating, the word must be a chain and the value is a constant $`B`$. (As in Step 2, words with n-links have values that are multiples of $`B`$, and they do not enter Step 5.) So $`k=rm+r+1`$ with $`m\geq1`$, and for other $`k`$ everything vanishes. With $`\hat b=B/\alpha`$ and $`M=m+1`$,

```math
A_2(s_1..s_M)=s_1s_M\hat b,\qquad A_2(\text{defect})=0,\qquad q(\texttt nD\,\text{defect}\,D\texttt n)=0.\tag{10}
```

**Step 5, the case $`k=rm+r+1`$.** Let $`L=k-r+2=rm+3`$, the length of a chain of $`M`$ elements. For a chain $`\sigma=(\sigma_1..\sigma_m)`$ and $`1\le j\le m-1`$ let $`x_j`$ be $`\sigma`$ with $`\bar\sigma_j`$ inserted after $`\sigma_j`$, and put $`P_j(\sigma)=\sigma_mq_{L-1}(\texttt nDx_j)`$, $`P_j'(\sigma)=\sigma_1q_{L-1}(x_jD\texttt n)`$. Leading sources are now only chains with `n`D and D`n` at the ends. By (R1), (R2) longer words that could contribute to a shorter $`W`$ have a change next to an end. Words of length $`k`$ of this kind vanish by (4) and Step 3. Words of length $`k-1`$ that start and end in this way vanish by the zero facts if $`r=4`$, and for $`r=3`$ they have the length $`L`$ itself.

 1. $`W=\texttt nDx_jD\texttt n`$, length $`k`$: $`\alpha P_j+\alpha P'_j-\sigma_jB=0`$, so $`P_j+P'_j=\sigma_j\hat b`$.
 2. $`W=c_i`$, the chain $`(s_1..s_M)`$ with $`\bar s_i`$ after $`s_i`$, length $`L`$, $`2\le i\le m-1`$: (X2) gives $`-s_iA_2=-s_is_1s_M\hat b`$. (X1) at the ends gives $`-s_Mq_{L-1}(x_iD\texttt n)`$ with $`\sigma=(s_1..s_m)`$ and $`-s_1q_{L-1}(\texttt nDx_{i-1})`$ with $`\sigma=(s_2..s_M)`$. Replacing an inner change by `n` or removing another change gives defects. Multiply by $`-s_1s_M`$: $`s_i\hat b+P'_i(s_1..s_m)+P_{i-1}(s_2..s_M)=0`$. With item 1, $`P_{i-1}(s_2..s_M)=P_i(s_1..s_m)-2s_i\hat b`$.
 3. $`W=c_1`$, $`m\ge2`$: the left end now gives (X2) $`s_1J`$, where $`J=q_{L-1}(\texttt p\bar s_1\dots s_M\texttt p)`$ has distance $`r-1`$ between $`\bar s_1`$ and $`s_2`$. So $`-s_M\hat b+s_1J-s_Mq_{L-1}(x_1D\texttt n)=0`$.
  To get $`J`$ extend its word by D`n` to length $`k`$: $`\alpha s_MJ+s_1K=0`$ with $`K=q_{k-1}(\texttt n.^{r-3}(s_2..s_M)D\texttt n)`$ from (X1) on the left. Replace the last `n` of the $`K`$ word by $`\tau`$, length $`k`$: $`-\tau K+\beta s_2A_2(s_2..s_M,\tau)=0`$, so $`K=\beta\hat b`$ and $`J=-s_1s_M\rho\hat b`$. Hence $`P'_1=-(1+\rho)s_1\hat b`$ and $`P_1=(2+\rho)s_1\hat b`$.
 4. $`W=c_m`$: the right end gives (X1) $`-s_M\Omega`$ with $`\Omega=q_{L-1}(\texttt p s_1..s_m\bar s_m\texttt p.^{r-3}\texttt n)`$. So for $`m\geq2`$: $`-s_ms_1s_M\hat b-s_1q_{L-1}(\texttt nDx_{m-1})-s_M\Omega=0`$, that is $`P_{m-1}(s_2..s_M)=-s_m\hat b-s_1\Omega`$.
  To get $`\Omega`$ put `n`D in front, length $`k`$: $`\alpha s_1\Omega+(\alpha-\beta)s_mY-s_mB=0`$ with $`Y=q_L(\texttt nD\texttt p s_1..s_m\bar s_m\texttt p)`$. To get $`Y`$ replace its first `n` by $`\tau`$, length $`L+1`$: $`-\tau Y+\bar s_mA_2(\tau,s_1..s_m)=0`$, so $`Y=-\hat b`$. So $`s_1\Omega=(2-\rho)s_m\hat b`$ and $`P_{m-1}(s_2..s_M)=-(3-\rho)s_m\hat b`$.

 Take all signs $`+`$. For $`m\geq2`$, $`P_{m-1}=(2+\rho)\hat b+2(m-2)\hat b=-(3-\rho)\hat b`$, so

```math
(2m+1)\hat b=0.\tag{11}
```

 For $`m=1`$ the word $`c_1=\texttt p s_1\bar s_1\dots s_2\texttt p`$ has both special ends: $`-s_2\hat b+s_1J-s_2\Omega=-s_2\hat b(1+\rho+2-\rho)=-3s_2\hat b=0`$. So $`B=0`$. $`\square`$

### 6.4 Case III: $`d=0`$, $`e\ne0`$ ($`b,g`$ arbitrary)

Now the longest coupling is the $`e`$ term. It adds the string `.n`, or both letters of `n.n`, at distance 4 from a change. The structure is that of 6.3 with n-links `pnp` in all places, $`\alpha`$ replaced by $`e`$, and `n.n` in place of `n`D. A defect is an n-link in which `n` is replaced by a change $`\tau`$. By (X1) it arises with the coefficient $`-\tau`$. $`c^i`$ is the chain with the $`i`$-th n-link replaced in this way. Links without `n` have the weight zero, so leading words with such links vanish.

**Steps 1 and 2.** For $`w`$ of length $`k`$ that ends `τ'p` the word $`w\,`$`n.n` of length $`k+3`$ has the right coefficient $`e\tau'`$. A left source needs `n.np`$`s`$. So all words with a change next to an end vanish except $`F_1(c)=q(\texttt{n.n}c)`$ and $`G_1(c)=q(c\,\texttt{n.n})`$, with $`s_mF_1+s_1G_1=0`$. Replacing the last `n` of $`G_1`$ by $`\tau`$ gives $`-\tau G_1(c)-s_1F_1(c')=0`$ as before. So $`G_1=s_1C`$, $`F_1=-s_mC`$ on n-chains and $`k=4m+2`$.

*More zero facts.* (Z0) If $`w`$ of length $`k`$ ends `τ'pn` and starts `p`$`s`$, put `n.n` in front, length $`k+3`$. The right source would have length $`k+2`$, so $`q(w)=0`$. If $`w=\texttt{np}s\dots\tau'\texttt{pn}`$, replace the last `n` by $`\tau`$, length $`k+1`$: the left source is $`b\,q_k(\texttt p..\texttt p)=0`$, so $`q(w)=0`$. If $`w=\texttt{n.n}c'\texttt n`$ with $`c'`$ ending $`\tau'\texttt p`$, or $`w=\texttt{np}s..\texttt{pn.n}`$, the same replacement (on the side where `n` is at distance 2 from a change) gives as only other source $`e`$ or $`b`$ times words of length at most $`k`$ that start and end with `p` next to a change, or $`q_{k-1}(\texttt np..\texttt p)`$. The latter vanish by (Z1), (Z2). So these $`q(w)`$ vanish.
(Z1) $`q_{k-1}(\texttt p s..\tau'\texttt p)=0`$: add `n.n` on the right, length $`k+2`$. Sources: $`e\tau'`$ times this word and $`e\tau'q_k(\texttt p s..\tau'\texttt{pn})=0`$ by (Z0). A left source would have length $`k+1`$.
(Z2) $`q_{k-1}(\texttt{np}s..\tau'\texttt p)=0`$ in the same way, with $`q_k(\texttt{np}s..\tau'\texttt{pn})=0`$. (For this word the replacement argument of (Z0) uses only $`q_k(\texttt p..\texttt p)=0`$, so there is no circle.)

**Step 3, $`k=4m+2`$.** Let $`A=q_{k-3}`$, $`m\geq2`$.

 * (Z3) $`q_{k-1}(\texttt nc^i\texttt n)=0`$: replace the last `n` by $`\tau'`$, length $`k`$. The left sources are $`b`$ (and $`e`$) times $`q_{k-1}(\texttt p..\texttt p)=0`$. A leading source $`F_1`$ would need `n.np` at the start and a chain. Replacing $`s_1`$ by `n` gives `n.np`$`\tau`$ only for $`i=1`$, and then $`\tau`$ and $`s_2`$ have distance 2. So it is zero. (Z4) $`q_{k-2}(\texttt nc^i)=0`$ and its mirror image: add `n.n` on the right, length $`k+1`$. Sources: $`es_m[q_{k-2}(\texttt nc^i)+q_{k-1}(\texttt nc^i\texttt n)]`$ and from the left $`b`$ or $`e`$ times $`q_k(c^i\texttt{n.n})=0`$, a defect.
 * $`W=\texttt{n.n}c^i`$, length $`k`$: $`es_1[A(c^i)+q_{k-2}(\texttt nc^i)]-\tau F_1(c)-s_mB_i=0`$, so $`es_1s_mA(c^i)=B_i(s_1..s_{m-1})-\tau C`$ for $`1\le i\le m-1`$. Here $`B_i=q_{k-1}(\texttt{n.n}x^i\texttt{n.n})`$ for $`i\le m-2`$, and $`B_{m-1}=\omega=q_{k-1}(\texttt{n.np}s_1..s_{m-1}\texttt p\tau\texttt{pn})`$.
 * $`W=c^i\texttt{n.n}`$: $`es_1s_mA(c^i)=B_{i-1}(s_2..s_m)+\tau C`$ for $`i\geq2`$, and $`=H_1+\tau C`$ for $`i=1`$ with $`H_1=q_{k-1}(\texttt{np}\tau\texttt p s_2..s_m\texttt{pn.n})`$.
 * $`H_1`$: replace the last `n` by $`\tau'`$, length $`k`$. $`-\tau'H_1`$ from the right. (X1) produces $`\tau`$ from $`F_1(s_2..s_m,\tau')=-\tau'C`$, which gives $`+\tau\tau'C`$. D from the left gives multiples of $`q_{k-1}(\texttt p..\texttt p)=0`$. So $`H_1=\tau C`$. In the same way, replacing the first `n` of the word of $`\omega`$, $`\omega=-\tau C`$.

 So $`B_1=3\tau C`$, $`B_{i-1}(s_2..)=B_i(s_1..)-2\tau C`$, and for equal signs $`B_{m-1}=3\tau C+2(m-2)\tau C=-\tau C`$. Hence $`2mC=0`$. For $`m=1`$, $`k=6`$: $`W=\texttt{np}\tau\texttt p s\texttt p`$ gives $`-s\,q_5(\texttt{np}\tau\texttt{pn})-\tau F_1=0`$ with $`F_1=-sC`$, so $`q_5(\texttt{np}\tau\texttt{pn})=\tau C`$. The mirror word $`\texttt p s\texttt p\tau\texttt{pn}`$ gives $`-s\,q_5(\texttt{np}\tau\texttt{pn})-\tau sC=0`$, so it is $`-\tau C`$. So $`C=0`$. (D terms are multiples of $`q_5(\texttt p..\texttt p)=0`$.)

**Step 4.** As in 6.3: for $`w=\texttt ny\texttt n`$ replace the last `n` by $`\tau`$. $`\delta=2,3`$ give $`q_k`$ or $`q_{k-1}`$ of `p..p`, which vanish. $`\delta=4`$ with site 3 equal to `n` gives $`es[A_2+q_{k-1}(\texttt{np}s..)]=esA_2`$ with $`A_2=q_{k-2}(\texttt p..\texttt p)`$. So $`\tau q(\texttt{n.n}c\,\texttt{n.n})=es_1A_2(c\oplus\tau)`$. In $`W=c'\texttt{n.n}`$ the additional source $`q_{k-1}(c'\texttt n)`$ vanishes: add `n.n` in front, length $`k+2`$, and use $`q_k(\texttt nc'\texttt n)=0`$ from (Z0). A right source would have length $`k+1`$. So the leading part is a constant $`B`$ on n-chains, $`k=4m+5`$, and with $`\hat b=B/e`$, $`M=m+1`$: $`A_2(s_1..s_M)=s_1s_M\hat b`$ and $`A_2=0`$ on defects. For $`k=5`$ the leading part is a multiple of `n.n.n`, as in $`H`$. For other $`k`$ it vanishes. ($`k\le4`$ included.)

**Step 5, $`k=4m+5`$, $`m\ge1`$.** $`L=k-2`$. Let $`x^j`$ be the chain $`(\sigma_1..\sigma_m)`$ with the $`j`$-th n-link replaced by $`\tau`$, and $`P_j=\sigma_mq_{L-1}(\texttt{n.n}x^j)`$, $`P'_j=\sigma_1q_{L-1}(x^j\texttt{n.n})`$.

Zero facts, each with its mirror image.
 * (Z5) $`q_{k-1}(\texttt p\tau\texttt p s_2..s_M\texttt{pn.n})=0`$: replace the last `n` by $`\tau'`$, length $`k`$. The other sources are $`q_{k-1}(\texttt{np}s_2..\tau'\texttt p)=0`$ and leading words with a change next to an end.
 * (Z6) $`q_{k-2}(\texttt nx^j\texttt{n.n})=0`$: replace the last `n` by $`\tau'`$, length $`k-1`$. From the left $`b`$ or $`e`$ times $`A_2`$ of defects, which is zero. All sources of length $`k-1`$ start with `np`, end with $`\tau'`$`p`, and vanish by (Z2). Longer sources and (R2) sources have a change next to both ends or start `n`, end `p`, and vanish.
 * (Z7) $`q_{k-2}(\texttt{np}\tau\texttt p s_2..s_M\texttt{pn})=0`$: replace the last `n` by $`\tau'`$, length $`k-1`$. The change $`\tau'`$ has distance 2 from $`s_M`$. From the left $`A_2`$ of defects, zero. Sources of length $`k-1`$ are of the form (Z2), or $`X(c')=q_{k-1}(\texttt{n.n}c')`$ with $`c'=(s_2,..,s_M,\tau')`$, all n-links except the last distance, which is 2. Put $`Y(c')=q_{k-1}(c'\texttt{n.n})`$. The word $`\texttt{n.n}c'\texttt{n.n}`$ of length $`k+2`$ gives $`\tau'X(c')+s_2Y(c')=0`$, because $`q_k(\texttt{n.n}c'\texttt n)=q_k(\texttt nc'\texttt{n.n})=0`$. Replace the last `n` in $`Y(c')`$ by $`\tau''`$, length $`k`$: $`-\tau''Y(c')-s_2X(c'')=0`$, where $`c''=(s_3,..,\tau',\tau'')`$ has the defect one step further left. The other leading sources vanish. After finitely many steps the distance 2 is the first one. Then the source is `np`$`\tau'`$…, which vanishes by (Z2). So $`X=Y=0`$.

 1. $`W=\texttt{n.n}x^j\texttt{n.n}`$, length $`k`$: $`e[P_j+P'_j]-\tau B=0`$ by (Z6). So $`P_j+P_j'=\tau\hat b`$.
 2. $`W=c^i`$, length $`L`$: $`-\tau s_1s_M\hat b-s_Mq(x^i\texttt{n.n})-s_1q(\texttt{n.n}x^{i-1})=0`$ for $`2\le i\le m-1`$. So $`P_{i-1}(s_2..s_M)=P_i(s_1..s_m)-2\tau\hat b`$.
 3. $`i=1`$: the left end gives $`-s_1J`$ with $`J=q_{L-1}(\texttt{np}\tau\texttt p s_2..s_M\texttt p)`$. Add `n.n` on the right, length $`k`$: $`es_M[J+q_{k-2}(\texttt{np}\tau..\texttt{pn})]-\tau B+(\text{multiples of (Z5)})=0`$. By (Z7) $`J=\tau s_M\hat b`$. So $`P_1'=-2\tau\hat b`$ and $`P_1=3\tau\hat b`$.
 4. $`i=m`$: by the mirror image $`\Omega=q_{L-1}(\texttt p s_1..s_m\texttt p\tau\texttt{pn})=\tau s_1\hat b`$, and $`P_{m-1}(s_2..s_M)=-2\tau\hat b`$.

 For equal signs and $`m\ge2`$: $`3\tau\hat b+2(m-2)\tau\hat b=-2\tau\hat b`$, so $`(2m+1)\hat b=0`$. For $`m=1`$: $`-\tau s_1s_2\hat b-s_1J-s_2\Omega=-3\tau s_1s_2\hat b=0`$. $`\square`$

This proves Theorem C (i).

### 6.5 Case IV: flip and hop, $`g=0`$ ($`h\ne0`$, $`x=1`$)

Put $`\beta=b/h`$. Let $`\mathrm{alt}_s`$ denote the word `p s s̄ s … p` of the length in question.

**Length $`k+2`$.** Only (T1) and (T2) extend a word by two. $`W`$ has a right source iff it ends `p s s̄ p` (source ends `n`) or `s s̄ s p` (source ends `s p`), and a left source iff it starts `p s s̄ p` or `p s s̄ s`. Every word $`w`$ of length $`k`$ can be extended on the right. So $`q(w)`$ is $`\pm q(w')`$ or zero, where $`w'`$ is shifted by two sites. If $`w`$ starts with `n`, or `p s p`, or `p s s̄ p` (then $`w'`$ starts with `n`), we get zero. So $`q(w)\neq0`$ needs that $`w`$ starts `p s s̄ s` and that this holds again after each shift. Hence $`w=\mathrm{alt}_s`$. For odd $`k`$ the word $`\mathrm{alt}_s`$ of length $`k+2`$ gives $`-2sh\,q(\mathrm{alt}_s)=0`$. This includes $`k=3`$. ($`k=1`$ is excluded by $`E(\texttt p\tau\texttt p)=-\tau q(\texttt n)`$.) So $`k`$ is even. Put $`A=q(\mathrm{alt}_+)`$, $`B=q(\mathrm{alt}_-)`$ and $`\varepsilon=(-1)^{k/2}`$.

**Length $`k+1`$.** Sources of length $`k`$ are $`\mathrm{alt}_\pm`$. Extension by one gives from them: $`\mathrm{alt}`$ of length $`k+1`$ by (X2), $`\mathrm{alt}\cdot`$`n` with coefficient $`b`$ times the last sign, and words that end `s̄ p s p` or start in the mirror way by (T2).

 * $`W=\mathrm{alt}_s`$: $`-2sh\,q_{k-1}(\mathrm{alt}_s)+s(A+B)=0`$. So $`q_{k-1}(\mathrm{alt}_\pm)=(A+B)/2h`$.
 * $`W=\mathrm{alt}_s`$ followed by `n`: $`-bs\,q(\mathrm{alt}_s)-sh\,q_{k-1}(\cdot)=0`$. So the word $`\mathrm{alt}_s`$ with $`k-4`$ changes followed by `n` has the value $`-\beta q(\mathrm{alt}_s)`$. In the mirror image, `n` followed by a word that ends with the sign `+` has the value $`-\beta B`$, and with last sign `-` it is $`-\beta A`$.
 * Let $`k\geq6`$. $`P_{i,j}`$ is $`q_{k-1}`$ of `p`$`\,(+-)^{i/2}`$`p`$`(-+)^{j/2}`$`p` with $`i,j`$ even, $`i+j=k-4`$. The word of this type of length $`k+1`$ with $`j=2`$ has on the right the source `..pn`, coefficient $`+h`$, and gives $`P_{k-6,2}=-\beta A`$ (if $`k\ge8`$). For $`j\ge4`$ it gives $`P_{i-2,j}=-P_{i,j-2}`$. So $`P_{i,j}=(-1)^{j/2}\beta A`$. The word with $`i=2`$ has on the left the source `np..`, coefficient $`+h`$, value $`-\beta B`$. It gives $`P_{2,k-6}=-\beta B`$. Comparison gives

```math
b(B-\varepsilon A)=0.\tag{12}
```

 For $`k=6`$ the word `p+-p-+p` gives $`-bA-bB=0`$, which is (12).
 * $`V_{i,j}`$, $`q_{k-1}`$ of `p`$`L`$`p`$`R`$`p` with $`L=-+..-`$ and $`R=-+..-`$ both of odd length: the shift by two gives $`V_{i-2,j+2}=-V_{i,j}`$, and for $`i=1`$ the extended word starts `p-p` and has no left source. So $`V=0`$. In the same way $`q_{k-1}(\texttt pL\texttt{p.n})=0`$.
 * Let $`u`$ have length $`k-1`$, start with `np`, and either end with `n` or have a second separator (a `p` between two changes). Extend $`u`$ on the right by two. The new word $`W`$ starts with `np`, so it has no left source of type T. A leading word that extends by one to a word starting with `np` does so by D, and then $`W`$ is `np` followed by the changes of $`\mathrm{alt}_\pm`$, with no second separator. So $`q_{k-1}(u)=0`$, and the same holds for the mirror image. These words are the sources of type (T1), extension by one, in the equations of length $`k`$ below.

**Length $`k`$.** For odd $`i\ge1`$, even $`j\geq2`$, $`i+j=k-3`$ let $`W_{i,j}=`$ `p`$`L`$`p`$`R`$`p` with $`L=-+..-`$ of length $`i`$ and $`R=-+..+`$ of length $`j`$. Let $`U_{i,j}`$ be $`q_{k-2}`$ of the same type with $`i+j=k-5`$. All leading contributions: $`W_{i,j}`$ has an odd number $`k-3`$ of changes and $`\mathrm{alt}_\pm`$ has $`k-2`$. T changes the number by an even amount. X must fill the separator with `+`, coefficient $`B`$. (X3 removes the change `+` between two changes `-` from $`\mathrm{alt}_-`$.) So, with $`y=q_{k-2}(\texttt p-+..-\texttt{pn})`$ ($`k-5`$ changes),
 * $`W_{1,j}`$, $`j\geq4`$: $`B-\beta B-hU_{1,j-2}=0`$. (The left source is `np..`, (X1), coefficient $`+1`$. The right (X2) source is a $`V`$.)
 * $`W_{i,j}`$, $`i\ge3`$, $`j\geq4`$: $`B-P_{i-1,j}-hU_{i,j-2}+hU_{i-2,j}=0`$.
 * $`W_{k-5,2}`$, $`k\ge8`$: $`B-P_{k-6,2}+hy+hU_{k-7,2}=0`$.
 * $`W=\texttt p-+..-\texttt{pn}`$ with $`k-3`$ changes: $`-b\,q_{k-1}(\mathrm{alt}_-)`$ from D, $`+hy`$ from (T2) on the left, $`+\beta A`$ from (X2) on the left, and $`-B`$ from (X3), which removes the last change `+` of $`\mathrm{alt}_-`$ and leaves $`-n`$ at the last site. So $`hy=B+\frac\beta2(B-A)`$.

 Add the equations for $`i=1,3,\dots,k-5`$. All $`U`$ cancel. $`\sum_{i\ge3}P_{i-1,k-3-i}=\beta A\sum_{j=2,4..k-6}(-1)^{j/2}=-\frac{1+\varepsilon}2\beta A`$. So

```math
0=\tfrac{k-4}2B-\beta B+\tfrac{1+\varepsilon}2\beta A+B+\tfrac\beta2(B-A)=\tfrac{k-2}2B-\tfrac\beta2(B-\varepsilon A)=\tfrac{k-2}2B.\tag{13}
```

 For $`k=6`$ the only equation is $`B-\beta B+hy=0`$, which is $`2B-\frac\beta2(A+B)=2B=0`$. The transpose of $`Q`$ also commutes with $`H`$, and it exchanges $`A`$ and $`B`$. So $`A=0`$ too. For $`k=4`$: the last item reads $`-\frac\beta2(A+B)+q_3(\texttt{n.n})-B=0`$, and its transpose $`\frac\beta2(A+B)-q_3(\texttt{n.n})+A=0`$. So $`A=B`$, and the leading part is a multiple of that of $`H`$. $`\square`$

### 6.6 Case V: hop with $`g\neq0`$ ($`h\ne0`$, any $`x`$ including $`0`$)

**Length $`k+2`$.** Extension by two: (T1), (T2), and D with $`g`$, which adds `.n` after an ending `s p`, coefficient $`gs`$. On the left $`W`$ has a source iff it starts `p s s̄ p`, `p s s̄ s` or `n.ps`. A *token word* is `[n.]p` followed by pairs `σσ̄` that are joined either directly with alternating signs or by `pp`, followed by `p[.n]`. The parts in brackets are optional, and for $`k=4`$ the word `n..n` is included. Token words have even length. **Claim: $`q(w)=0`$ if $`w`$ is not a token word.** Shift by two again and again. A word that starts `p s` must continue with `s̄`. If the third change is $`s`$, the shifted word starts `p s` again. If the next letter is `p`, the shifted word starts with `n`, and then it must continue `.ps'`, which in $`w`$ is `pp` after the pair. At the right end an `n` is replaced by a pair, which requires `p.n` after a complete pair. If the number of changes in the last alternating part is odd, the word shifts into $`\mathrm{alt}_s`$ of odd length, and $`\mathrm{alt}_s`$ of length $`k+2`$ gives $`-2sh\,q(\mathrm{alt}_s)=0`$. All other words reach a start without left source. So for odd $`k\geq3`$ the leading part is zero. For $`k=1`$ the word `n` is excluded if $`x\neq0`$, and it is $`\mathcal N`$ if $`x=0`$.

 Let $`k\geq4`$ be even, $`A=q(\texttt p(+-)^{(k-2)/2}\texttt p)`$ and $`G=gA/h`$. Words of length $`k+2`$ give:
 * $`\texttt{n.p}(+-)^{(k-2)/2}\texttt p`$: $`h\,q(\texttt{n.p}(+-)^{(k-4)/2}\texttt p)+gA=0`$. The value is $`-G`$.
 * $`\texttt p(+-)^{k/2-1}\texttt{p.n}`$: $`q(\texttt p(+-)^{(k-4)/2}\texttt{p.n})=-G`$.
 * For $`Q^-_{j,m}=q(\texttt p(-+)^j\texttt{pp}(+-)^m\texttt p)`$, $`j,m\ge1`$, $`2j+2m=k-4`$: the word with $`j=1`$, $`m\geq2`$ gives $`Q^-_{1,m-1}=q(\texttt{n.p}(+-)^{m}\texttt p)=-G`$, and $`j\ge2`$ gives $`Q^-_{j,m-1}=-Q^-_{j-1,m}`$. So $`Q^-_{j,m}=(-1)^jG`$. With $`m=1`$ on the right, $`q(\texttt p(-+)^j\texttt{p.n})=Q^-_{j-1,1}=(-1)^{j-1}G`$ for $`j\ge2`$, and for $`j=1`$ it is $`+G`$ in the same way.
 * $`\texttt{p+-pp}(+-)^{m+1}\texttt p`$: $`Q^+_{1,m}:=q(\texttt{p+-pp}(+-)^m\texttt p)=G`$ for $`m\geq1`$.
 
 For $`k=4`$: $`\texttt{n.p}s\bar s\texttt p`$ gives $`q(\texttt ps\bar s\texttt p)=\frac hg\,q(\texttt{n..n})`$ for both $`s`$. So the leading part is a multiple of that of $`H`$. Let $`k\ge6`$.

**Zero facts at length $`k-1`$.** Let $`u`$ be a word of length $`k-1`$ with an inner letter `n`. The equations for words of length $`k+1`$ shift $`u`$ by two as before. Leading words can contribute to such $`W`$ only by extending by one, and this never produces a letter `n` that has nontrivial letters on both sides, because token words have `n` only at the ends. So $`q_{k-1}(u)`$ is a multiple of the coefficient of the shifted word as long as `n` is inside. It vanishes if $`u`$ starts `n.n`, `n..n` or `np`, or if $`u`$ starts with `p` and an odd number of alternating changes followed by `p`. (After shifts it starts `p s p`.) The mirror images hold.

**Length $`k`$.** Let $`S_{0,m}=q_{k-2}(\texttt{n.n.p}(+-)^m\texttt p)`$ and $`S_{j,m}=q_{k-2}(\texttt p(-+)^j\texttt{pn.p}(+-)^m\texttt p)`$ for $`m\geq1`$, with $`2j+2m=k-8`$. For $`m=0`$ replace `p(+-)^m p` at the end by `.n`, that is $`S_{0,0}=q_{k-2}(\texttt{n.n..n})`$, $`S_{j,0}=q_{k-2}(\texttt p(-+)^j\texttt{pn..n})`$.

 We use the words $`W`$ obtained from $`S_{j,m}`$ words by one more pair on the right. They have an even number of changes, so X contributes nothing from token words. D would have to add the inner `n` to a word with a gap that is not a token gap. T contributes only by (T3), since the other hops do not create an inner `n`. The words of length $`k-1`$ that can be extended to $`W`$ by one site are of the types in the zero facts.
 * $`W=\texttt{n.n.p}(+-)^{m+1}\texttt p`$: (T3) with $`\sigma`$ at site 2 and the term $`n_{i-1}n_{i+1}`$: $`-h[Q^+_{1,m+1}-Q^-_{1,m+1}]=-2hG`$. From the right $`+hS_{0,m}`$ if $`m\geq1`$, and $`-hS_{0,0}`$ if $`m=0`$. So $`S_{0,m}=2G`$ for $`m\ge1`$ and $`S_{0,0}=-2G`$.
 * $`W=\texttt p(-+)^j\texttt{pn.p}(+-)^{m+1}\texttt p`$, $`j\ge1`$: (T3) removes the last pair of $`(-+)^{j+1}`$: $`-hQ^-_{j+1,m+1}`$. From the left $`-hS_{0,m+1}`$ if $`j=1`$, and $`+hS_{j-1,m+1}`$ if $`j\geq2`$. From the right $`+hS_{j,m}`$ if $`m\ge1`$, and $`-hS_{j,0}`$ if $`m=0`$. By induction $`S_{j,m}=(-1)^{j+1}(j+2)G`$ for $`m\ge1`$, $`j\geq1`$, and $`S_{j,0}=-(-1)^{j+1}(j+2)G`$.
 * $`W=\texttt p(-+)^J\texttt{pn..n}`$ with $`J=(k-6)/2\geq1`$: (T3) gives $`-h\,q(\texttt p(-+)^{J+1}\texttt{p.n})=-h(-1)^JG`$. From the left $`+hS_{J-1,0}=-h(-1)^J(J+1)G`$ for $`J\ge2`$, and $`-hS_{0,0}=2hG`$ for $`J=1`$. From the right nothing, since the last change is at distance 5 from the last `n`. So

```math
-(-1)^J(J+2)\,hG=0.\tag{14}
```

 * $`k=6`$: $`W=\texttt{n.n..n}`$ gives by (T3) $`-h[q(\texttt{p+-p.n})-q(\texttt{p-+p.n})]=2hG=0`$.

 So $`G=0`$, $`A=0`$, and all token words vanish, since each is a multiple of $`A`$ by the shift equations. This proves Theorem C (ii). $`\square`$

**Conclusion for row 2.** For $`x=1`$ and $`(c,ab+b^2)\ne(0,1)`$ row 2 is of type (i) with $`g=2c`$, $`d=e=0`$. Every translation invariant local charge is a combination of $`H`$ and 1. So there is no hierarchy. On the line $`c=0`$, $`ab+b^2=1`$ section 5 gives the hierarchy. This completes Theorem B. $`\blacksquare`$

## 7. Scope

* Which part of section 6 is needed for what. Row 2 needs only Case I ($`c=0`$) and Case II with $`r=3`$ ($`c\ne0`$). Case II with $`r=4`$ and Cases III, IV and V are used only for the wider reading of the question in the Corollary.

* The absence statement is about translation invariant operators of finite range, on one ring with $`N\ge2k+6`$. It does not exclude quasi-local charges or charges that depend on the position.
* The hierarchy statement is about commuting transfer matrices with finite auxiliary space and local charges of unbounded range. It holds for all real parameters listed in the rows, also at the points where the intertwiner has poles.
* The transfer matrices are defined for $`N\geq2w-2`$, which is 4, 6 or 8.
