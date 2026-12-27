# The bound $`d^8\le C_4E`$ holds, so among $`n\ge4`$ the power $`2n`$ is right only for $`n=4`$

## 0. Statement, conventions, comparison

Notation of the problem: $`V_\mu(t)=\int e^{it\cdot x}d\mu`$, $`P_\mu=|V_\mu|^2`$ on $`|t|\le1`$, $`T_\mu(s,t)=\mathrm{Re}[V_\mu(s)V_\mu(t)V_\mu(-s-t)]`$ on $`|s|,|t|,|s+t|\le1`$, $`E=\sup|T_\mu-T_\nu|`$, $`d=\min\{W_1(\mu,\nu),W_1(\mu,\nu^-)\}`$. Images are probabilities on the closed unit disk with at most $`n`$ atoms and barycenter 0.

**Theorem A.** For $`n=4`$ there is a finite $`C_4`$ with $`d^{8}\le C_4E`$ whenever $`P_\mu=P_\nu`$. The power 8 cannot be lowered.

**Theorem B.** For every $`n\ge5`$ there are two centered probabilities on a segment, each with exactly $`n`$ atoms, with $`P_\mu=P_\nu`$ everywhere, such that their contractions by $`h\in(0,1]`$ satisfy $`d(h)=h\,d(1)`$ with $`d(1)\gt 0`$ and $`E(h)\le K h^{2n+2}`$. So no finite $`C_n`$ exists for any $`n\ge5`$. More generally $`d^{\gamma}\le CE`$ fails for every $`\gamma\lt 2n+2`$.

So among the integers $`n\ge4`$ the answer to the question is yes for $`n=4`$ and no for all others.

**What was known and what is new.** The proposers' note (Zhang and Cui, commit 8133885c) proves $`d^{4n-4}\lesssim E`$, proves $`d^{2n}\lesssim E`$ for $`n=3`$ and for products of factors with at most $`n+1`$ sites in total, gives the tuned factors of Lemma 9, and states the test $`p+q\gt 2n`$. Issue #10640 (Qian) disproves the bound for $`n=5`$ and $`n=6`$ with $`p+q=2n+2`$, by cancelling one site in each image. It leaves $`n=4`$ open. Section 5.2 of its proof mentions an "exploratory classification" of four-point supports. It names the two pairs of distinct supports $`\{0,1,2,4\}`$, $`\{0,1,3,4\}`$ and $`\{0,1,2,5\}`$, $`\{0,1,3,5\}`$, reports that neither gave $`p+q\gt 8`$, and remarks that $`n=5`$ appears to be the threshold. No proof of completeness, no weights and no estimate are given there. Issue #10666 (Soga) proves the counterexamples for every $`n\ge5`$ with factor degrees $`(m,m+1)`$ and $`(m,m+2)`$, and leaves $`n=4`$ open. **New here is Theorem A**, the proof that the bound is true at $`n=4`$, together with the proof that the list of pairs is complete (for arbitrary positions, equal supports and fewer atoms), the weights of all pairs, namely the families F1, F2, F3 of Proposition 4, and the uniform estimate. The two pairs of distinct supports were already named in #10640. Theorem A completes the answer for every $`n\ge4`$. Theorem B is the result of #10666. Part B gives a proof that was found independently, with the same factor degrees and cancelled sites, so that this text decides every $`n`$ by itself.

**Conventions.** Signed measures have finitely many atoms and real weights. $`\alpha^-`$ is the image of $`\alpha`$ under $`x\mapsto-x`$. $`\|\alpha\|`$ is total variation. For a signed measure of mass 1, the cumulants $`\kappa_j(\alpha)`$ are defined by the formal series $`\log\int e^{zx}d\alpha=\sum_j\kappa_jz^j/j!`$. They are additive under convolution, $`\kappa_j(\alpha^-)=(-1)^j\kappa_j(\alpha)`$, a translation changes only $`\kappa_1`$, and a dilation by $`L`$ multiplies $`\kappa_j`$ by $`L^j`$. With $`m_j`$ the moments, $`\kappa_3=m_3-3m_2m_1+2m_1^3`$ and $`\kappa_5=m_5-5m_4m_1-10m_3m_2+20m_3m_1^2+30m_2^2m_1-60m_2m_1^3+24m_1^5`$. "Check" refers to an exact check in `verify.py`.

**An identity.** For complex $`X,Y`$ with $`|X|=|Y|`$,

```math
(X-Y)(X-\overline Y)=X^2-2X\,\mathrm{Re}Y+|Y|^2=2X(\mathrm{Re}X-\mathrm{Re}Y). \tag{1}
```

# Part A. The bound holds for $`n=4`$

## A1. Reduction to a line

Let $`\mu,\nu`$ be admissible with at most 4 atoms. There are at most 32 nonzero vectors $`z=x-y`$ or $`z=x+y`$ with $`x`$ an atom of $`\mu`$ and $`y`$ of $`\nu`$. Take 33 unit vectors at the angles $`j\pi/33`$. The condition $`|v\cdot z|\lt \sin(\pi/66)|z|`$ restricts $`v`$, modulo sign, to an open arc of length $`\pi/33`$, so each $`z`$ excludes at most one of them. For a remaining $`v`$ project both images to the line $`\mathbb Rv`$. A coupling of the projected measures lifts to a coupling of the original ones, and each cross distance is at most $`1/\sin(\pi/66)`$ times its projection. So $`d(\mu,\nu)\le d(\mu_v,\nu_v)/\sin(\pi/66)`$. The projected data are the original data on the baselines parallel to $`v`$. So $`P_{\mu_v}=P_{\nu_v}`$ and $`E`$ does not increase. It suffices to prove the bound for centered probabilities on $`[-1,1]`$ with at most 4 atoms. (This is section 4 of the proposers' note.)

## A2. A lower bound for $`E`$ by cumulants

**Lemma 1.** Fix $`N`$, $`W`$ and $`I=[-1/2,1/2]`$. Let $`F`$ be the set of functions $`f(t)=\sum_{j\le N}a_je^{i\omega_jt}`$ with $`a_j\in\mathbb C`$ and $`\omega_j\in[-W,W]`$. There is $`c\gt 0`$ with $`\sup_I|fg|\ge c\sup_I|f|\sup_I|g|`$ for $`f,g\in F`$. For each $`j`$ there is $`K_j`$ with $`|f^{(j)}(0)|\le K_j\sup_I|f|`$.

*Proof.* Each $`f\in F`$ solves $`\prod_j(\partial_t-i\omega_j)f=0`$ and is determined by $`\omega\in[-W,W]^N`$ and its initial vector $`(f,f',\dots,f^{(N-1)})(0)`$. The solution and each of its derivatives depend continuously on these data, uniformly on $`I`$. The solutions with initial vector of maximum norm 1 form a compact family of analytic functions, none identically zero, also when frequencies coincide. On it $`\sup_I|f|`$ has a positive minimum and $`|f^{(j)}(0)|`$ a finite maximum. On pairs from this family $`\sup_I|fg|`$ has a positive minimum, because the product of two nonzero analytic functions is not identically zero, and $`\sup_I|f|`$ has a finite maximum. The claims follow by homogeneity. $`\square`$

**Lemma 2.** There is $`c_0\gt 0`$ such that for centered probabilities $`\mu,\nu`$ on $`[-1,1]`$ with at most 4 atoms and $`P_\mu=P_\nu`$ on $`[-1,1]`$, and for $`j,k\in\{3,5\}`$,

```math
E\ \ge\ c_0\,|\kappa_j(\mu)-\kappa_j(\nu)|\ |\kappa_k(\mu)+\kappa_k(\nu)| .
```

*Proof.* Let $`f(t)=V_\mu(t)^2V_\mu(-2t)`$ and $`g(t)=V_\nu(t)^2V_\nu(-2t)`$ on $`I`$. Then $`|f|=|g|`$, $`|f|\le1`$, and $`\mathrm{Re}f-\mathrm{Re}g`$ is the difference of the data at $`(t,t)`$. Identity (1) gives $`|(f-g)(f-\bar g)|\le2E`$ on $`I`$. The functions $`f-g`$ and $`f-\bar g`$ have at most 128 exponential terms with frequencies in $`[-4,4]`$. By Lemma 1, $`\sup_I|f-g|\,\sup_I|f-\bar g|\le K E`$. Near 0

```math
\log f(t)=2\log V_\mu(t)+\log V_\mu(-2t)=\sum_{j\ge2}\kappa_j(\mu)\bigl(2+(-2)^j\bigr)\frac{(it)^j}{j!},
```

and the same holds for $`g`$ and $`\nu`$, and for $`\bar g`$ and $`\nu^-`$. The $`j`$-th Taylor coefficient of the logarithm is a polynomial in the derivatives of the function at 0 through order $`j`$, because the value at 0 is 1. These derivatives are bounded by $`4^i`$ for order $`i`$. So by Lemma 1, $`|2-2^j||\kappa_j(\mu)-\kappa_j(\nu)|\le K\sup_I|f-g|`$ and $`|2-2^k||\kappa_k(\mu)+\kappa_k(\nu)|\le K\sup_I|f-\bar g|`$ for odd $`j,k\le5`$. For $`j,k\in\{3,5\}`$ the factors $`2-2^j`$ and $`2-2^k`$ are not zero. $`\square`$

## A3. All homometric pairs with at most 4 atoms

$`P_\mu=P_\nu`$ on an interval gives equality of the entire functions $`V_\mu(t)V_\mu(-t)`$ and $`V_\nu(t)V_\nu(-t)`$. So the weighted difference distributions agree. Assume $`d\gt 0`$. Then the common largest difference $`L\in(0,2]`$ is positive. Write $`\mu,\nu`$ as images of probabilities $`U,V`$ on $`[0,1]`$ under maps $`s\mapsto x_0+Ls`$, where $`U`$ and $`V`$ both have atoms at 0 and 1. The pair $`(U,V)`$ may be changed by reflecting $`U`$ or $`V`$ at $`1/2`$ and by exchanging them.

**Lemma 3 (factors).** Let $`U,V`$ be real polynomials of degree $`N`$ with nonzero constant terms, $`U(1)=V(1)\neq0`$ and $`UU^*=VV^*`$, where $`F^*(z)=z^{\deg F}F(1/z)`$. Then $`U=CB`$, $`V=CB^*`$ with real polynomials with nonzero constant terms and $`\deg C+\deg B=N`$.

*Proof.* Let $`C=\gcd(U,V)`$, $`U=CB`$, $`V=CG`$ with $`B,G`$ coprime of equal degree. Then $`BB^*=GG^*`$, so $`B`$ divides $`G^*`$ and $`G^*=\kappa B`$, $`G=\kappa B^*`$. From $`U(1)=V(1)\ne0`$ we get $`\kappa=1`$. $`\square`$

We may scale $`C`$ and $`B`$ to constant term 1. This multiplies $`U`$ and $`V`$ by one positive factor, since $`U_0\gt 0`$. So below $`U`$ and $`V`$ are only determined up to a common positive factor, and all their coefficients must be nonnegative. Replacing $`V`$ by $`V^*=C^*B`$ exchanges the roles of $`C`$ and $`B`$. If $`\deg C=0`$ or $`\deg B=0`$, or if $`C=\pm C^*`$ or $`B=\pm B^*`$, then $`V\in\{U,U^*\}`$ and $`d=0`$.

**Proposition 4.** If $`d\gt 0`$, then up to reflections of $`U`$ and $`V`$, their exchange, and a common positive factor, $`(U,V)`$ is one of the following. In all cases $`U=C*B`$ and $`V`$ is a translate of $`C*B^-`$.

- **2x2.** $`C=\delta_0+p\,\delta_y`$, $`B=\delta_0+r\,\delta_{1-y}`$, $`p,r\gt 0`$, $`0\lt y\le1/2`$.
- **Grid.** Step $`1/3`$, $`C=1+tz`$, $`B=1+b_1z+b_2z^2`$, $`t,b_2\gt 0`$, and $`b_1\ge0`$ or $`b_1^2\le b_2`$.
- **F1.** Step $`1/4`$, $`C=1+tz`$, $`B=1-tz+z^2+\beta z^3`$, $`0\lt t\lt 1`$, $`\beta\gt 0`$.
- **F2.** Step $`1/4`$, $`C=1+kz+cz^2`$, $`B=1-kz+bz^2`$, $`b\gt 1\gt c\gt 0`$, $`k=\sqrt{1+bc}`$.
- **F3.** Step $`1/5`$, $`C=1-sz+(s^2-1)z^2`$, $`B=1+sz+z^2+s^{-1}z^3`$, $`s\gt \sqrt2`$.

*Proof.* **Supports.** Let $`X,Y`$ be the supports of $`U,V`$. Let $`D(X)`$ be the set of differences of points of $`X`$ in $`(0,1)`$. All weights are positive, so $`D(X)=D(Y)`$.

*Two atoms.* If $`|X|=2`$ then $`D(X)=\emptyset`$, so $`|Y|=2`$. The product and the sum of the weights agree, so $`V`$ is $`U`$ or its reflection and $`d=0`$.

*Three and three atoms.* $`\{x,1-x\}=\{y,1-y\}`$, so $`Y=X`$ after a reflection.

*Four and three atoms.* Let $`X=\{0,x_1,x_2,1\}`$ and $`D(Y)=\{y,1-y\}`$. Then $`x_1\lt x_2`$ lie in $`D(Y)`$, so $`x_1+x_2=1`$. Also $`x_2-x_1=1-2x_1\in\{x_1,1-x_1\}`$, so $`x_1=1/3`$. Both supports lie in the grid of step $`1/3`$.

*Four and four atoms.* Let $`X=\{0,x_1,x_2,1\}`$, $`A=\{x_1,1-x_1,x_2,1-x_2\}`$, $`e=x_2-x_1`$, and define $`y_1\lt y_2`$, $`A'`$, $`f`$ in the same way for $`Y`$. Then $`A\cup\{e\}=A'\cup\{f\}`$, and $`A,A'`$ are invariant under $`s\mapsto1-s`$.

Case $`A=A'`$. If $`x_1+x_2=1`$ then $`y_1,y_2`$ are the two elements of $`A`$ and $`Y=X`$. Otherwise $`A`$ consists of two different classes $`\{x_i,1-x_i\}`$ and $`Y`$ has one inner point in each. So after a reflection $`Y=X`$, or $`Y`$ has the inner points $`x_1`$ and $`1-x_2`$. In the second case assume that $`Y`$ is neither $`X`$ nor its reflection, so $`x_1,x_2\ne1/2`$. Here $`f=|1-x_1-x_2|\neq0`$. If $`e=f`$, then $`x_2=1/2`$ or $`x_1=1/2`$, which is excluded. So $`e,f\in A`$. Since $`e\lt x_2`$ and $`e\lt 1-x_1`$, we have $`e=x_1`$ or $`e=1-x_2`$. A reflection of $`X`$ exchanges these two and keeps $`Y`$. So let $`x_2=2x`$ with $`x=x_1\lt 1/2`$. Then $`|1-3x|\in\{x,2x,1-x,1-2x\}`$. The equations with $`1-3x`$ give $`x=1/4`$, $`1/5`$, $`0`$, $`0`$. The equations with $`3x-1`$ give $`x=1/2`$, $`1`$, $`1/2`$, $`2/5`$. Here $`x=1/4`$ is excluded because $`x_2\ne1/2`$. For $`x=1/5`$ the supports are $`\{0,1,2,5\}/5`$ and $`\{0,1,3,5\}/5`$. For $`x=2/5`$ they are $`\{0,2,4,5\}/5`$ and $`\{0,1,2,5\}/5`$, the same pair up to reflection and exchange.

Case $`A\ne A'`$. The set $`A\setminus A'`$ is contained in $`\{f\}`$ and is invariant under $`s\mapsto1-s`$, so it is empty or $`f=1/2`$ and it is $`\{1/2\}`$. The same holds for $`A'\setminus A`$ and $`e`$. After an exchange $`A\setminus A'=\{1/2\}`$. Then $`1/2\in A`$, so $`A'\setminus A=\emptyset`$ and $`A=A'\cup\{1/2\}`$. So one inner point of $`X`$ is $`1/2`$, the other is $`x\ne1/2`$, and $`A'=\{x,1-x\}`$. Hence $`y_1+y_2=1`$ and $`y_2-y_1=f=1/2`$, so $`Y=\{0,1,3,4\}/4`$ and $`x\in\{1/4,3/4\}`$. After a reflection $`X=\{0,2,3,4\}/4`$.

So there are four cases: (i) $`X=Y`$, (ii) both supports in the grid of step $`1/3`$, (iii) $`X=\{0,2,3,4\}/4`$ and $`Y=\{0,1,3,4\}/4`$, (iv) $`X=\{0,3,4,5\}/5`$ and $`Y=\{0,2,4,5\}/5`$ or $`\{0,1,3,5\}/5`$.

**Weights, case (i), three atoms.** If the inner point is not $`1/2`$, the three differences are distinct, all three products $`u_iu_j`$ agree, and so $`U=V`$. If it is $`1/2`$, Lemma 3 applies with $`N=2`$ and degrees $`(1,1)`$. $`C=1+tz`$, $`B=1+rz`$, $`U=(1,t+r,tr)`$. Since $`tr\gt 0`$ and $`t+r\gt 0`$, both are positive. This is the type 2x2 with $`y=1/2`$.

**Case (i), four atoms, $`x_1+x_2\neq1`$.** Write $`d_{ij}`$ for the difference of atoms $`i\lt j`$ and number the atoms $`0,1,2,3`$. The only possible coincidences are $`d_{01}=d_{12}`$ ($`x_2=2x_1`$), $`d_{01}=d_{13}`$ ($`x_1=1/2`$), $`d_{02}=d_{23}`$ ($`x_2=1/2`$) and $`d_{12}=d_{23}`$ ($`x_1=2x_2-1`$). If $`x_2\ne2x_1`$ and $`x_1\neq1/2`$, the products $`u_0u_1`$, $`u_0u_3`$, $`u_1u_3`$ are determined separately. So $`u_0,u_1,u_3`$ agree with $`v_0,v_1,v_3`$, and by the total mass $`U=V`$. If $`x_1\ne2x_2-1`$ and $`x_2\ne1/2`$ the same holds with the atoms $`0,2,3`$. If both fail, then, since $`x_1+x_2\ne1`$ and $`x_1\lt x_2`$, $`(x_1,x_2)`$ is $`(1/4,1/2)`$ or $`(1/2,3/4)`$. Reflect both images if necessary to get $`X=Y=\{0,2,3,4\}/4`$ with weights $`u_0,u_2,u_3,u_4`$. The lags 4 and 3 give $`v_0=\lambda u_0`$, $`v_4=u_4/\lambda`$, $`v_3=u_3/\lambda`$ with $`\lambda\gt 0`$. Lag 1 gives $`v_2+v_4=\lambda(u_2+u_4)`$. Insert this in lag 2, $`v_2(v_0+v_4)=u_2(u_0+u_4)`$, multiply by $`\lambda^2`$ and put $`\Lambda=\lambda^2`$:

```math
(\Lambda(u_2+u_4)-u_4)(\Lambda u_0+u_4)-\Lambda u_2(u_0+u_4)=(\Lambda-1)\bigl(\Lambda u_0(u_2+u_4)+u_4^2\bigr)=0 .
```

So $`\Lambda=1`$ and $`U=V`$.

**Case (i), four atoms, $`x_1+x_2=1`$, $`x_1\ne1/3`$.** The classes of equal differences are $`\{01,23\}`$, $`\{02,13\}`$, $`\{03\}`$, $`\{12\}`$. Put $`\alpha=u_0+u_3`$, $`\alpha'=u_1+u_2=1-\alpha`$, $`\rho=u_0-u_3`$, $`\rho'=u_1-u_2`$. The first two classes give the invariants $`\frac12(\alpha\alpha'+\rho\rho')`$ and $`\frac12(\alpha\alpha'-\rho\rho')`$. So $`\alpha\alpha'`$ and $`\rho\rho'`$ are invariants, and so are $`P_0=u_0u_3`$ and $`P_1=u_1u_2`$. For $`V`$ the pair $`(\alpha,\alpha')`$ is the same or exchanged. If it is the same, then $`\rho^2=\alpha^2-4P_0`$ and $`\rho'^2=\alpha'^2-4P_1`$ agree, and with $`\rho\rho'`$ we get $`V=U`$ or its reflection. If it is exchanged and $`\alpha\ne\alpha'`$, then $`(\alpha^2-4P_0)(\alpha'^2-4P_1)=(\alpha'^2-4P_0)(\alpha^2-4P_1)`$ gives $`(P_0-P_1)(\alpha^2-\alpha'^2)=0`$. So $`P_0=P_1`$, the values of $`\rho^2`$ and $`\rho'^2`$ are exchanged, and up to reflection $`V=(u_1,u_0,u_3,u_2)`$ with $`u_0u_3=u_1u_2`$. This is the type 2x2 with $`y=x_1`$, $`p=u_1/u_0`$, $`r=u_2/u_0`$, where $`C*B^-`$ gives the reflection of this $`V`$. The case $`x_1=1/3`$ belongs to (ii).

**Case (ii).** $`N=3`$. After $`V\to V^*`$ if necessary $`\deg C=1`$. $`C=1+tz`$, $`B=1+b_1z+b_2z^2`$, $`U=(1,b_1+t,b_2+tb_1,tb_2)`$, $`V=(b_2,b_1+tb_2,1+tb_1,t)`$. The end weights are positive, so $`t,b_2\gt 0`$. If $`b_1\lt 0`$, then $`|b_1|\le t`$ and $`|b_1|\le b_2/t`$, so $`b_1^2\le b_2`$.

**Case (iii).** $`N=4`$, $`U_1=0`$, $`V_2=0`$. The support of $`V`$ is symmetric, so $`V\to V^*`$ is free.

*Degrees (1,3).* $`C=1+tz`$, $`B=1+b_1z+b_2z^2+b_3z^3`$, $`V=(b_3,b_2+tb_3,b_1+tb_2,1+tb_1,t)`$. $`U_1=b_1+t=0`$ and $`V_2=b_1+tb_2=0`$ with $`t=V_4\gt 0`$ give $`b_1=-t`$, $`b_2=1`$. $`V_0=b_3\gt 0`$ and $`U_2=1-t^2\gt 0`$. This is F1.

*Degrees (2,2).* $`C=1+c_1z+c_2z^2`$, $`B=1+b_1z+b_2z^2`$, $`V=(b_2,b_1+c_1b_2,1+c_1b_1+c_2b_2,c_1+c_2b_1,c_2)`$. So $`b_2,c_2\gt 0`$. $`U_1=0`$ gives $`b_1=-c_1`$ and $`V_2=0`$ gives $`c_1^2=1+b_2c_2`$. Then $`U_2=b_2+c_2-c_1^2=-(1-b_2)(1-c_2)\gt 0`$, so exactly one of $`b_2,c_2`$ is larger than 1. $`V\to V^*`$ exchanges $`C`$ and $`B`$, so assume $`b_2\gt 1\gt c_2`$. $`V_1=c_1(b_2-1)\gt 0`$ gives $`c_1\gt 0`$. This is F2.

**Case (iv).** $`N=5`$, $`U_1=U_2=0`$. After $`V\to V^*`$ if necessary the degrees are $`(1,4)`$ or $`(2,3)`$, and $`V`$ has the support $`\{0,2,4,5\}`$ or $`\{0,1,3,5\}`$.

*Degrees (1,4).* $`C=1+tz`$, $`t=V_5\gt 0`$. $`U_1=U_2=0`$ give $`b_1=-t`$, $`b_2=t^2`$. Then $`V_3=b_1+tb_2=t(t^2-1)`$ and $`V_4=1+tb_1=1-t^2`$. Exactly one of $`V_3,V_4`$ is zero in both supports. This is impossible.

*Degrees (2,3).* $`C=1+c_1z+c_2z^2`$, $`c_2=V_5\gt 0`$, $`b_3=V_0\gt 0`$. $`U_1=0`$ gives $`b_1=-c_1`$, $`U_2=0`$ gives $`b_2=c_1^2-c_2`$. Then $`V_4=c_1+c_2b_1=c_1(1-c_2)`$ and $`V_3=1+c_1b_1+c_2b_2=(1-c_2)(1+c_2-c_1^2)`$. Exactly one of them is zero, so $`c_2\ne1`$. If $`V_4=0`$, then $`c_1=0`$, $`b_1=0`$, $`b_2=-c_2`$ and $`V_2=b_1+c_1b_2+c_2b_3=c_2b_3\gt 0`$, but the support $`\{0,1,3,5\}`$ needs $`V_2=0`$. So $`V_3=0`$ and the support is $`\{0,2,4,5\}`$. Then $`c_1^2=1+c_2`$, $`b_2=1`$, and $`V_1=b_2+c_1b_3=0`$ gives $`c_1=-1/b_3\lt 0`$. With $`s=-c_1`$ we get $`c_2=s^2-1`$, $`b_1=s`$, $`b_3=1/s`$, and $`V_4=s(c_2-1)\gt 0`$ gives $`s\gt \sqrt2`$. This is F3. $`\square`$

The example $`(1,4,3,0,4)/12`$, $`(2,5,0,3,2)/12`$ in section 13 of the proposers' note is the member $`t=\beta=1/2`$ of F1, after a reflection of the first image. Indeed $`4U=(4,0,3,4,1)`$ and $`4V=(2,5,0,3,2)`$ for these values.

The checker compares this with all supports in $`\{0,\dots,N\}`$ for $`N\le80`$ and with all homometric pairs of span at most 8 with integer weights up to 8. These finite tests are not part of the proof.

## A4. Transport and asymmetry

For a signed measure $`\alpha`$ of mass 0 let $`\|\alpha\|_{tr}=\int|\alpha((-\infty,x])|dx`$. For a difference of two probabilities it is $`W_1`$. It is a norm, it is translation invariant, and $`\|\alpha*\beta\|_{tr}\le\|\alpha\|\,\|\beta\|_{tr}`$. If $`\alpha`$ lives on an interval of length $`\ell`$, then $`\|\alpha\|_{tr}\le\ell\|\alpha\|`$. For $`\beta`$ of any mass and its translate $`\beta_s`$ by $`s`$, $`\|\beta-\beta_s\|_{tr}\le|s|\|\beta\|`$.

For $`B`$ of mass 1 let $`B_c`$ be its translate with mean 0 and

```math
a(B)=\|B_c-B_c^-\|_{tr}.
```

**Lemma 5.** Let $`B,S`$ have mass 1 and live on an interval of length $`\ell`$, and let $`S`$ be symmetric about some point. Then $`a(B)\le2\ell(1+\|S\|)\|B-S\|`$.

*Proof.* We have $`S_c=S_c^-`$, so $`a(B)\le2\|B_c-S_c\|_{tr}`$. The means differ by at most $`\ell\|B-S\|`$, since $`\int(x-x_0)d(B-S)`$ does not depend on $`x_0`$. Move both by the mean of $`B`$, then move $`S`$ by the difference of the means. This gives $`\|B_c-S_c\|_{tr}\le\ell\|B-S\|+\ell\|B-S\|\|S\|`$. $`\square`$

**Lemma 6 (two sites).** Let $`B`$ have weights $`1-p,p`$ at $`0,\ell`$ with $`0\lt p\lt 1`$. Then $`a(B)=4\ell\min(p,1-p)|1-2p|`$, $`|\kappa_3(B)|=\ell^3p(1-p)|1-2p|\ge\ell^2a(B)/8`$ and $`a(B)\le\ell/2`$.

*Proof.* By symmetry let $`p\le1/2`$. The positions of $`B_c`$ are $`-p\ell`$ and $`(1-p)\ell`$. The cumulative function of $`B_c-B_c^-`$ is $`-p`$, $`1-2p`$, $`-p`$ on the three gaps between $`-(1-p)\ell,-p\ell,p\ell,(1-p)\ell`$, which have lengths $`(1-2p)\ell,2p\ell,(1-2p)\ell`$. The sum is $`4p(1-2p)\ell\le\ell/2`$. The formula for $`\kappa_3`$ is the third central moment of a two-point law. Finally $`\min(p,1-p)\le2p(1-p)`$. $`\square`$

**Lemma 7 (three sites).** For each $`T`$ there is $`c_T\gt 0`$ such that every $`w=(w_0,w_1,w_2)`$ on the sites $`0,1,2`$ with mass 1 and $`\|w\|\le T`$ satisfies $`\max(|\kappa_3|,|\kappa_5|)\ge c_Ta(w)`$.

*Proof.* Put $`\delta=w_2-w_0`$ and $`\sigma=w_0+w_2`$. About the site 1 the odd moments are $`\delta`$ and the even ones $`\sigma`$, so (check, claim 2)

```math
\kappa_3=\delta g_3,\ g_3=1-3\sigma+2\delta^2,\qquad\kappa_5=\delta g_5,\ g_5=1-15\sigma+30\sigma^2+20\delta^2-60\sigma\delta^2+24\delta^4 .
```

If $`g_3=0`$, then $`\delta^2=(3\sigma-1)/2`$ and $`g_5=-3(2\sigma-1)(\sigma-1)`$. So the common zeros are $`Z=\{(\tfrac12,\pm\tfrac12),(1,\pm1)\}`$ in the coordinates $`(\sigma,\delta)`$. The Jacobian of $`(g_3,g_5)`$ is not zero at these points (check, claim 2). Let $`\rho`$ be the distance to $`Z`$. By this and compactness $`\max(|g_3|,|g_5|)\ge c\min(1,\rho)`$ on the set $`\|w\|\le T`$. The four points of $`Z`$ are measures with two equal atoms on adjacent sites or one atom at an end. These are symmetric, so Lemma 5 gives $`a(w)\le K\rho`$. Lemma 5 with the symmetrization $`(\sigma/2,w_1,\sigma/2)`$ gives $`a(w)\le K|\delta|`$. If $`\rho\ge1/4`$, then $`\max(|\kappa_3|,|\kappa_5|)\ge c|\delta|/4\ge c'a(w)`$. If $`\rho\lt 1/4`$, then $`|\delta|\ge1/4`$ and $`\max(|\kappa_3|,|\kappa_5|)\ge c\rho/4\ge c'a(w)`$. $`\square`$

## A5. The estimate in each family

Let $`\Phi(U,V)`$ be the maximum of $`|\kappa_j(U)-\kappa_j(V)||\kappa_k(U)+\kappa_k(V)|`$ over $`(j,k)\in\{(3,3),(3,5),(5,3)\}`$. Let $`\hat d=\min\{W_1(U_c,V_c),W_1(U_c,V_c^-)\}\le2`$. Here $`U,V`$ are normalized to mass 1. Both numbers do not change under reflections and exchange of $`U,V`$. For $`U=C*B`$ and $`V=C*B^-`$ up to translation, with $`C,B`$ of mass 1, additivity gives

```math
\Phi=4\max_{(j,k)}|\kappa_j(B)\kappa_k(C)|,\qquad\hat d\le\min\{\|C\|a(B),\|B\|a(C)\}, \tag{2}
```

because $`U_c-V_c=C_c*(B_c-B_c^-)`$ and $`U_c-V_c^-=B_c*(C_c-C_c^-)`$.

**Proposition 8.** There is $`c\gt 0`$ with $`\Phi\ge c\,\hat d^{\,8}`$ for all pairs of Proposition 4.

*Proof.* Constants $`c,K\gt 0`$ are absolute and may change. The grid steps $`1/3,1/4,1/5`$ only change constants, so in the last four families we use step 1. We show $`\Phi\ge c\,a(B)a(C)`$ there, with $`\|B\|,\|C\|\le6`$. Then $`\Phi\ge c\hat d^2\ge c'\hat d^8`$.

**2x2.** By Lemma 6, $`\Phi\ge4\cdot\frac{y^2a(C)}8\cdot\frac{(1-y)^2a(B)}8\ge\frac{y^2}{64}a(C)a(B)`$, and $`y\ge2a(C)`$. So $`\Phi\ge a(C)^3a(B)/16\ge\hat d^4/16\ge c\hat d^8`$.

**Grid.** $`C`$ is a positive two-site measure, so $`|\kappa_3(C)|\ge a(C)/8`$. If $`b_1\lt 0`$, then $`|b_1|\le\sqrt{b_2}\le(1+b_2)/2`$ and $`\|B\|\le3`$. If $`b_1\ge0`$, then $`\|B\|=1`$. Lemma 7 gives $`\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)`$. The orders used are $`(3,3)`$ and $`(5,3)`$.

**F1.** Again $`|\kappa_3(C)|\ge a(C)/8`$. Put $`q=2-t\in(1,2)`$. $`B`$ has weights $`(1,-t,1,\beta)/(q+\beta)`$ and $`\|B\|\le3`$. Put $`S=(1,-t,1)/q`$ and $`\theta=\beta/(q+\beta)`$. Then $`B=(1-\theta)S+\theta\delta_3`$, so Lemma 5 with $`S`$ and with $`\delta_3`$ gives $`a(B)\le K\min(\theta,1-\theta)\le K\beta/(1+\beta)^2`$. By computation (check, claim 2)

```math
\kappa_3(B)=\frac{4\beta[q(2q-3)-\beta(2q+3)]}{(q+\beta)^3},\qquad\kappa_5(B)=\frac{4\beta N_5}{(q+\beta)^5},
```

```math
N_5=8q^4-45q^3+60q^2+(120q+105q^2-88q^3)\beta+(60+105q+88q^2)\beta^2-(45+8q)\beta^3 .
```

Consider $`G_i=\kappa_i(B)(1+\beta)^2/\beta`$ for $`i=3,5`$, continuous on $`[1,2]\times[0,\infty)`$. As $`\beta\to\infty`$, $`G_3\to-4(2q+3)`$ uniformly in $`q`$. If $`G_3=0`$, then $`\beta=q(2q-3)/(2q+3)`$ with $`q\in[3/2,2]`$, and there $`(2q+3)^3N_5=192q^4(3-q)(3q-1)\gt 0`$ (check, claim 2). So $`G_3`$ and $`G_5`$ have no common zero, and $`\max(|G_3|,|G_5|)\ge c`$. Hence $`\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)`$.

**F2.** Here $`1\lt k\lt \sqrt{1+b}`$. Put $`M_C=1+k+c`$ and $`M_B=1-k+b`$. $`C`$ is positive, and $`M_C\le3k`$. From $`k/(1+b)\lt 1/\sqrt{1+b}\lt 1/\sqrt2`$ we get $`(1-1/\sqrt2)(1+b)\le M_B\le1+b`$, so $`\|B\|\le6`$. Lemma 7 applies to $`C`$ and to $`B`$. The formula for $`\kappa_3`$ in Lemma 7 gives

```math
\kappa_3(C)=-\frac{(1-c)N_C}{M_C^3},\ N_C=k^2-k(1+c)-8c,\qquad\kappa_3(B)=\frac{(b-1)N_B}{M_B^3},\ N_B=k^2+k(1+b)-8b .
```

By Lemma 5 with the symmetrization, $`a(C)\le K(1-c)/M_C`$. So $`|\kappa_3(C)|\ge c\,a(C)|N_C|/k^2`$. For $`B`$ we have $`a(B)\le Kk(b-1)/(1+b)^2`$. For $`b\le2`$ this is Lemma 5 with the symmetrization, since $`k\gt 1`$. For $`b\ge2`$ it is Lemma 5 with $`S=\delta_2`$, since $`\|B-\delta_2\|\le2(1+k)/M_B\le4k/M_B`$ and $`(b-1)/(b+1)\ge1/3`$. So $`|\kappa_3(B)|\ge c\,a(B)|N_B|/(k(1+b))`$.

Claim: $`\max\{|N_C|/k^2,\ |N_B|/(k(1+b))\}\ge\varepsilon`$ for some $`\varepsilon\gt 0`$ in the whole family. Otherwise take a sequence along which both tend to 0. Since $`N_C/k^2=1-(1+c)/k-8c/k^2`$ and $`c\lt 1`$, $`k`$ stays bounded. Pass to a subsequence with $`k\to k_0\ge1`$, $`c\to c_0\in[0,1]`$ and $`b\to b_0\in[1,\infty]`$.

- If $`b_0=\infty`$, then $`c=(k^2-1)/b\to0`$ and $`N_C\to k_0^2-k_0=0`$, so $`k_0=1`$. But $`N_B/(k(1+b))\to1-8/k_0=-7`$. This is a contradiction.
- If $`b_0\lt \infty`$, then $`c_0(k_0+8)=k_0(k_0-1)`$, $`b_0(8-k_0)=k_0(k_0+1)`$ and $`b_0c_0=k_0^2-1`$. The product of the first two gives $`(k_0^2-1)(64-k_0^2)=k_0^2(k_0^2-1)`$, so $`k_0=1`$ or $`k_0^2=32`$. If $`k_0=1`$ then $`b_0=2/7\lt 1`$, a contradiction. If $`k_0^2=32`$, then $`c_0\le1`$ gives $`k_0^2-2k_0-8\le0`$, so $`k_0\le4`$, a contradiction.

So at each parameter $`|\kappa_3(C)|\ge ca(C)`$ or $`|\kappa_3(B)|\ge ca(B)`$. In the first case use $`\max(|\kappa_3(B)|,|\kappa_5(B)|)\ge ca(B)`$, in the second case the same for $`C`$. In both cases $`\Phi\ge c\,a(B)a(C)`$.

**F3.** $`\|C\|=(s+1)/(s-1)\lt 6`$, so Lemma 7 gives $`\max(|\kappa_3(C)|,|\kappa_5(C)|)\ge ca(C)`$. $`B`$ is positive with total weight $`(s+1)^2/s`$ before normalization. It is $`(1-\theta)S+\theta\delta_3`$ with the symmetric $`S=(1,s,1)/(s+2)`$ and $`\theta=(s+1)^{-2}`$, so $`a(B)\le K(s+1)^{-2}`$ by Lemma 5. By computation (check, claim 2)

```math
\kappa_3(B)=\frac{4s(s-1)(2s^2+7s+7)}{(s+1)^6}\ge\frac{c}{(s+1)^2}\qquad(s\ge\sqrt2).
```

So $`|\kappa_3(B)|\ge ca(B)`$, and $`\Phi\ge c\,a(B)a(C)`$ with the orders $`(3,3)`$ and $`(3,5)`$. $`\square`$

## A6. End of the proof

Let $`\mu,\nu`$ be as in A3, with $`d\gt 0`$. Cumulants scale by $`L^j`$. For $`(j,k)`$ in the list of $`\Phi`$ we have $`j+k\le8`$, and $`L\le2`$, so $`L^{j+k}\ge L^8/4`$. Lemma 2 and Proposition 8 give

```math
E\ \ge\ c_0\,\frac{L^8}4\,\Phi(U,V)\ \ge\ c\,L^8\hat d^{\,8}=c\,d(\mu,\nu)^8 .
```

With A1 this proves $`d^8\le C_4E`$ on the disk. The constant comes from compactness and is not computed.

**The power 8 is best.** Take $`m=1`$, $`M=2`$ and $`a=b=1/3`$ in Part B, with no cancelled site. All weights are positive, both images have 4 atoms, and the orders are $`5`$ and $`3`$. For example $`U=(5,45,84,28)/162`$ and $`V=(14,63,75,10)/162`$ (check, claim 3). By B5, $`E(h)\le Kh^8`$ and $`d(h)=hd(1)`$. So $`d^\gamma\le CE`$ fails for $`\gamma\lt 8`$. This was known from section 11 of the proposers' note. $`\square`$

# Part B. Every $`n\ge5`$

## B1. Tuned factors

For an integer $`m\ge1`$ and a real $`a`$ that is not an integer put $`c_0=1`$ and

```math
c_{k+1}=c_k\,\frac{(m-k)(m+a-k)}{(k+1)(k+1-a)},\qquad 0\le k\lt m. \tag{3}
```

**Lemma 9.** Let $`x_k=k-(m+a)/2`$. If $`S=\sum c_k\ne0`$, the normalized measure $`C=S^{-1}\sum_kc_k\delta_{x_k}`$ has zero moments of orders $`1,3,\dots,2m-1`$, and its moment of order $`2m+1`$ is not zero.

*Proof.* Put $`\tau=m+a`$. For $`j\ne l`$ we have $`x_j^2-x_l^2=(j-l)(j+l-\tau)\ne0`$, and $`2x_j=2j-\tau\neq0`$, since $`\tau`$ is not an integer. Let $`w_k=1/(x_k\prod_{l\ne k}(x_k^2-x_l^2))`$. Then

```math
w_k=\frac{2}{\prod_{l\ne k}(k-l)\ \prod_{l=0}^m(k+l-\tau)}=\frac{2(-1)^{m-k}}{k!(m-k)!\prod_{l=0}^m(k+l-\tau)},
```

and $`w_{k+1}/w_k=-\frac{m-k}{k+1}\cdot\frac{k-\tau}{k+m+1-\tau}=\frac{(m-k)(m+a-k)}{(k+1)(k+1-a)}`$. So $`c_k=w_k/w_0`$. For $`0\le r\le m`$ the leading coefficient of the Lagrange interpolation of $`y^r`$ at the $`m+1`$ distinct nodes $`y_k=x_k^2`$ is $`\sum_ky_k^r/\prod_{l\neq k}(y_k-y_l)=\sum_kw_kx_k^{2r+1}`$. It is 0 for $`r\lt m`$ and 1 for $`r=m`$. $`\square`$

This is the factor of section 11 of the proposers' note, with a free parameter. All $`c_k`$ are positive for $`|a|\lt 1`$. We need $`2\lt a\lt 3`$. In that case (3) gives

```math
c_0\gt 0,\quad c_1\lt 0,\quad c_2\gt 0,\ \dots,\ c_m\gt 0. \tag{4}
```

## B2. The two equations

Let $`m\ge2`$, $`D\in\{1,2\}`$, $`M=m+D\ge3`$ and $`n=m+M=2m+D`$. Every $`n\ge5`$ occurs exactly once. Let $`c`$ be the list (3) for $`(m,a)`$ and $`b_0,\dots,b_M`$ the list (3) for $`(M,b)`$ with $`0\lt b\lt 1`$, so $`b_k\gt 0`$. Let $`b'_k=b_{M-k}/b_M`$. Replacing $`k`$ by $`M-1-k`$ in (3) shows that $`b'`$ is the list (3) for $`(M,-b)`$. Put

```math
U_k=\sum_ic_ib_{k-i},\qquad V_k=\sum_ic_ib'_{k-i},\qquad 0\le k\le n .
```

We ask for $`V_1=0`$ and $`U_2=0`$. The first one, $`c_1+b_1'=0`$, reads

```math
\frac{m(m+a)}{a-1}=\frac{M(M-b)}{1+b}
```

and is solved by $`a=A_n/A_d`$ with

- $`D=1`$: $`A_n=(m^2-m-1)b+2m^2+2m+1`$, $`A_d=m^2+m+1-(2m+1)b`$,
- $`D=2`$: $`A_n=(m^2-m-2)b+2m^2+4m+4`$, $`A_d=m^2+3m+4-(2m+2)b`$.

Put $`\Delta=(m^2+3m+1)b-1`$ for $`D=1`$ and $`\Delta=(m+1)b-2`$ for $`D=2`$. Put $`(f,g)=(\frac{m+1}2,\frac{m(m+1)^2}2)`$ for $`D=1`$ and $`(f,g)=(1,m+2)`$ for $`D=2`$. Substitution of $`a`$ gives the identities (check, claim 4)

```math
U_2=\frac{f\,Q}{(2-b)(1+b)\Delta},\qquad U_1=\frac{2bM(M+1)}{1-b^2},\qquad V_2=\frac{f(M-b)R}{(1+b)^2(2+b)\Delta},\tag{5}
```

```math
c_1b_2+c_2b_1=\frac{g(M^2-b^2)G_1}{(2-b)(1-b^2)\Delta},\qquad c_1b'_2+c_2b'_1=\frac{g(M-b)^2G_2}{(1+b)^2(2+b)\Delta},\tag{6}
```

with the following polynomials. For $`D=1`$:

- $`Q=(6m^2+7m+2)b^3-(8m^3+22m^2+14m+4)b^2-(4m^5+26m^4+51m^3+45m^2+13m+2)b+2m^5+4m^4+5m^3+7m^2+8m+4`$
- $`R=(6m^2+7m+2)b^3-(6m^3-m^2-2m)b^2-(16m^3+28m^2+25m+6)b+2m^4+2m^3+3m^2+4m+4`$
- $`G_1=2m^3+2m^2+m-4-(2m^3+6m^2-m-3)b-(4m+1)b^2`$
- $`G_2=2m^3+2m^2+m-4-(4m^2-m+3)b+(4m+1)b^2`$

For $`D=2`$:

- $`Q=(3m^2+6m+3)b^3-(4m^3+21m^2+32m+15)b^2-(2m^5+19m^4+61m^3+85m^2+49m+12)b+m^5+8m^4+33m^3+80m^2+106m+60`$
- $`R=(3m^2+6m+3)b^3-(3m^3+6m^2+9m+6)b^2-(7m^3+25m^2+37m+15)b+m^4+6m^3+21m^2+38m+30`$
- $`G_1=m^4+4m^3+5m^2+2-(m^4+5m^3+4m^2-3m-1)b-(2m^2+3m+1)b^2`$
- $`G_2=m^4+4m^3+5m^2+2-(2m^3+5m^2+8m+3)b+(2m^2+3m+1)b^2`$

**Lemma 10.** Let $`(\ell,u)=\left(\frac1{m^2+3m+1},\frac m{2m+5}\right)`$ for $`D=1`$ and $`(\ell,u)=\left(\frac2{m+1},\frac{m+3}{2m+3}\right)`$ for $`D=2`$. For every real $`m\ge2`$ we have $`0\lt \ell\lt u\lt 1`$, $`Q(\ell)\gt 0`$, $`Q(u)\lt 0`$, and for $`\ell\lt b\lt u`$ the quantities $`A_d`$, $`\Delta`$, $`A_n-2A_d`$, $`3A_d-A_n`$, $`R`$, $`G_1`$, $`G_2`$ are all positive.

*Proof.* Put $`m=2+x`$ with $`x\ge0`$. After multiplication by the positive denominators, $`Q(\ell)`$ and $`-Q(u)`$ are polynomials in $`x`$ with nonnegative coefficients and positive constant term. For the other seven put also $`b=(\ell+uy)/(1+y)`$. This maps $`0\lt y\lt \infty`$ onto $`(\ell,u)`$. After multiplication by a positive factor each quantity is a polynomial in $`x,y`$ with nonnegative coefficients, and at least one monomial $`y^j`$ without $`x`$ has a positive coefficient. So it is positive for $`x\ge0`$, $`y\gt 0`$. The checker computes all these coefficients with exact rational arithmetic (check, claim 4). $`\square`$

By the intermediate value theorem there is $`b\in(\ell,u)`$ with $`Q=0`$. Fix it. Then $`U_2=0`$, $`V_1=0`$, $`0\lt b\lt 1`$ and $`2\lt a\lt 3`$.

## B3. The other weights are positive

**Lemma 11.** $`U_k\gt 0`$ for $`k\ne2`$ and $`V_k\gt 0`$ for $`k\ne1`$, $`0\le k\le n`$.

*Proof.* $`U_0=V_0=1`$. By (5) and Lemma 10, $`U_1\gt 0`$ and $`V_2\gt 0`$. Let $`3\le k\le n`$ and let $`\beta`$ be $`b`$ or $`b'`$, with parameter $`\epsilon b`$, $`\epsilon=\pm1`$. For $`1\le k\le M`$

```math
\frac{\beta_{k-1}}{\beta_k}=\frac{k(k-\epsilon b)}{(M-k+1)(M+\epsilon b-k+1)} .
```

Numerator and denominator are products of positive factors, the numerator increases with $`k`$ and the denominator decreases. So this ratio increases with $`k`$. By (6) and Lemma 10, $`c_1+c_2\beta_1/\beta_2\gt 0`$. With $`\beta_j=0`$ outside $`0\le j\le M`$ consider $`S_k=c_0\beta_k+c_1\beta_{k-1}+c_2\beta_{k-2}`$.

- If $`k-1\le M`$, then $`k-1\ge2`$ and $`S_k\ge\beta_{k-1}(c_1+c_2\beta_{k-2}/\beta_{k-1})\ge\beta_{k-1}(c_1+c_2\beta_1/\beta_2)\gt 0`$.
- If $`k-1=M+1`$, then $`S_k=c_2\beta_M\gt 0`$.
- If $`k-1\gt M+1`$, then $`S_k=0`$.

The remaining terms $`c_i\beta_{k-i}`$ with $`i\ge3`$ are nonnegative by (4). In the last case the term $`i=k-M`$ satisfies $`3\le i\le m`$ and is positive. $`\square`$

## B4. The pair and its orders

The sums $`\sum U_k=\sum c_i\sum b_j`$ and $`\sum V_k=\sum c_i\sum b'_j`$ are positive by Lemma 11, so $`\sum c_i\neq0`$. Let $`C`$ and $`B`$ be the normalized centered measures of Lemma 9 for $`(m,a)`$ and $`(M,b)`$. Put

```math
\mu=C*B,\qquad\nu=C*B^- .
```

Up to a translation and the normalization, $`\mu`$ has the weights $`U_k`$ and $`\nu`$ the weights $`V_k`$ on $`n+1`$ consecutive sites. By Lemma 11 both are probabilities with exactly $`n`$ atoms. They are centered. $`V_B`$ and $`V_C`$ satisfy $`V(-t)=\overline{V(t)}`$, so $`|V_\mu|=|V_C||V_B|=|V_\nu|`$ on the whole line. Moreover

```math
V_\mu-V_\nu=V_C(V_B-\overline{V_B})=2iV_C\,\mathrm{Im}V_B,\qquad V_\mu-\overline{V_\nu}=2iV_B\,\mathrm{Im}V_C .
```

By Lemma 9 these begin at $`t=0`$ with nonzero terms of orders $`p=2M+1`$ and $`q=2m+1`$. So $`\mu\ne\nu`$, $`\mu\ne\nu^-`$, and $`p+q=2(m+M)+2=2n+2`$.

## B5. Contraction

Scale the pair so that its atoms lie in $`[-1,1]`$ and place it on a diameter of the disk. Every admissible pair or triple of baselines projects to an admissible one on the line. Let $`\mu_h,\nu_h`$ be the contractions by $`h`$. For an admissible triple put $`X=V_{\mu_h}(s)V_{\mu_h}(t)V_{\mu_h}(-s-t)`$ and define $`Y`$ in the same way for $`\nu_h`$. Since $`V_{\mu_h}(t)=V_\mu(ht)`$, the orders above and telescoping of the triple product give $`|X-Y|\le K_1h^p`$ and $`|X-\overline Y|\le K_2h^q`$ uniformly. Since $`|X|=|Y|`$, identity (1) applies.
All phases $`hx\cdot t`$ are at most 1 in absolute value, so $`|X|\ge\cos^3 1`$. Hence $`E(h)\le K_1K_2h^{2n+2}/(2\cos^31)`$. Also $`d(h)=h\,d(1)`$ with $`d(1)\gt 0`$. So $`d(h)^\gamma/E(h)\to\infty`$ for every $`\gamma\lt 2n+2`$, in particular for $`\gamma=2n`$. This proves Theorem B. $`\square`$

Remark. Identity (1) and the contraction argument are in the proposers' note. For $`n=5`$ and $`n=6`$ the factor sizes, the cancelled sites and the orders are those of #10640.

# What stays open

The best power for $`n\ge5`$. It is at least $`2n+2`$ by Theorem B and at most $`4n-4`$ by the proposers' note. For $`n=5`$ this is the range from 12 to 16. An explicit value of $`C_4`$ is not given.
