# Coexistence of the two magnetic Radon circles forces a disk (centrally symmetric tables)

## 0. Statement

**Setting.** $`\Omega`$ is a planar domain whose boundary is a closed $`C^\infty`$ curve with positive curvature, centrally symmetric about the origin $`O`$. A unit speed particle moves on counterclockwise arcs of radius $`R`$ and reflects specularly. $`R\gt \max\rho`$, where $`\rho`$ is the radius of curvature of the boundary. The phase cylinder consists of a boundary point and a strictly inward outgoing direction. An essential circle is a simple closed curve that winds once around this cylinder. The advance of one step along the boundary is lifted to lie strictly between $`0`$ and one perimeter.

**Theorem.** Suppose that at one value of $`R`$ the billiard map has two invariant essential circles that consist of four-periodic states, one of rotation number $`1/4`$ and one of rotation number $`3/4`$. Then the boundary is a circle centred at $`O`$.

The converse is clear, since for a disk both circles exist by rotational symmetry. The proof is computer assisted. Sections 1 to 6 are written arguments. They reduce the theorem to explicit inequalities in at most four real variables. Section 7 says how `verify.py` proves these inequalities by interval arithmetic. Section 8 concludes.

**What was known.** The question is item 1 of Section 14 of Bialy, arXiv:2610.33782, read for centrally symmetric tables. The reduction in Sections 1 and 2 (the action, the comparison principle, the two envelopes $`F_\pm\le C_\pm`$, the perpendicular partners at extrema) is due to Zhang and Cui (repository DelicateNorman/opposite-magnetic-fours, commit 62808fe). They used it to prove the theorem for tables close to a disk (closeness not effective, outer radius bounded away from $`R`$) and for one box of radii. It is repeated here with full proofs, because everything depends on it. Sections 3 to 7 are new.

We scale to $`R=1`$. Then $`\rho\lt 1`$ everywhere. $`J`$ is the rotation by $`+\pi/2`$, $`A\times B=(JA)\cdot B`$, $`P_0`$ is the perimeter, $`\gamma`$ the positively oriented arclength parametrisation, $`n`$ the outward normal and $`v=\gamma'`$ the tangent, so that $`Jv=-n`$ and $`Jn=v`$.

## 1. Action and comparison (Lemmas 1 and 2)

**Lemma 1.** (a) For each boundary point $`q`$ the unit disk $`\Delta_q`$ with centre $`q-n(q)`$ contains $`\bar\Omega`$, and $`q`$ is the only boundary point of $`\Omega`$ on its circle. (b) For distinct boundary points $`A,B`$ we have $`|A-B|\lt 2`$, and the counterclockwise unit arc from $`A`$ to $`B`$ of length less than $`\pi`$ has its interior in $`\Omega`$. It is transverse to the boundary at both ends. Every flight of the particle is such an arc. (c) Put

```math
H(u)=\arcsin(\sqrt u/2)+\tfrac14\sqrt{u(4-u)},\qquad L(s,t)=H(|\gamma(t)-\gamma(s)|^2)-\tfrac12\gamma(s)\times\gamma(t),\qquad s\lt t\lt s+P_0 .
```

If $`v_0,v_1`$ are the initial and final velocity of the flight from $`A=\gamma(s)`$ to $`B=\gamma(t)`$, then for the partial gradients with respect to the end points as free points of the plane

```math
\nabla_AL=-v_0+\tfrac12JA,\qquad \nabla_BL=v_1-\tfrac12JB .
```

(d) $`L_{12}\gt 0`$, and for fixed $`s`$ the outgoing angle $`\delta\in(0,\pi)`$ between $`v(s)`$ and $`v_0`$ increases from $`0`$ to $`\pi`$ with $`t`$.

*Proof.* (a) Let $`h`$ be the support function as a function of the normal angle, $`\rho=h+h''`$. The support function of $`\Delta_q`$ minus $`h`$ is a function $`w`$ with $`w=w'=0`$ at the normal angle of $`q`$ and $`w''+w=1-\rho\gt 0`$. The sine formula gives $`w(\psi_0+\psi)=\int_0^{\psi}\sin(\psi-\tau)(1-\rho)\,d\tau\gt 0`$ for $`0\lt |\psi|\le\pi`$ (with the obvious sign convention for negative $`\psi`$). So $`\bar\Omega\subset\Delta_q`$, and a common boundary point other than $`q`$ would have a common support line, which is excluded by $`w\gt 0`$.

(b) A central diameter of length $`2a`$, $`a=\max|\gamma|`$, lies in $`\Delta_q`$ and at most one of its ends is on the circle, so $`a\lt 1`$. The width in any direction is at most $`2a`$, and $`|A-B|\le|A|+|B|\le 2a\lt 2`$. Let $`C`$ be the centre of the short counterclockwise unit arc from $`A`$ to $`B`$ and $`D`$ the centre of some $`\Delta_q`$. $`D\ne C`$, since the circle of $`\Delta_q`$ contains at most one boundary point. For $`e\in\{A-C,B-C\}`$ we have $`|e-(D-C)|\le1=|e|`$, so $`e\cdot(D-C)\ge|D-C|^2/2\gt 0`$. An inner point of the short arc has the form $`C+\alpha e_1+\beta e_2`$ with $`\alpha,\beta\gt 0`$ and $`\alpha+\beta\gt 1`$ (arc shorter than $`\pi`$), so it satisfies the strict inequality and lies in the open disk $`\Delta_q`$. The table is the intersection of all $`\Delta_q`$, because each supporting half plane at $`q`$ contains $`\Delta_q`$. By compactness of the set of $`q`$ the inner points of the arc are interior points of $`\Omega`$. If the unit circle of the flight were tangent to the boundary at $`B`$, it would be equal to the circle of $`\Delta_B`$ (excluded above) or tangent to it from outside (excluded, since $`A\in\Delta_B`$). The same holds at $`A`$. Conversely a flight that starts at $`A`$ stays in $`\Delta_A`$, whose centre is not the flight centre since the start is transverse. The part of the flight circle in $`\Delta_A`$ is given by $`e\cdot(D-C)\ge|D-C|^2/2`$, which is an arc shorter than $`\pi`$. So the flight is the short arc to its first hit.

(c) $`H'(u)=\frac14\sqrt{(4-u)/u}`$ by differentiation. With $`\ell=|B-A|`$ and $`e=(B-A)/\ell`$ we get $`\nabla_BH=2H'(\ell^2)(B-A)=\sqrt{1-\ell^2/4}\,e`$. A counterclockwise unit arc with chord $`\ell`$ turns by $`2\arcsin(\ell/2)`$, so $`v_0=\sqrt{1-\ell^2/4}\,e-\frac12J(B-A)`$ and $`v_1=\sqrt{1-\ell^2/4}\,e+\frac12J(B-A)`$. Also $`\nabla_B(-\frac12A\times B)=-\frac12JA`$ and $`\nabla_A(-\frac12A\times B)=\frac12JB`$. Adding gives both formulas.

(d) By (b) an outgoing state at $`\gamma(s)`$ determines the first hit $`t`$, which depends smoothly on $`\delta`$ by transversality, and each $`t`$ occurs for exactly one $`\delta`$. So $`t\leftrightarrow\delta`$ is a diffeomorphism of $`(s,s+P_0)`$ onto $`(0,\pi)`$. As $`t\to s^+`$ the chord direction tends to $`v(s)`$ and $`\ell\to0`$, so $`\delta\to0`$. As $`t\to s+P_0`$, $`\delta\to\pi`$. So $`\partial\delta/\partial t\gt 0`$. From (c), $`L_1=-\cos\delta+\frac12J\gamma\cdot\gamma'(s)`$ and $`L_{12}=\sin\delta\,\partial\delta/\partial t\gt 0`$. $`\square`$

With the momentum $`p=\cos\delta-\frac12J\gamma\cdot\gamma'(s)`$ the billiard map $`T`$ is given by $`p=-L_1(s,t)`$, $`p'=L_2(s,t)`$, because reflection keeps the tangential velocity. So $`T`$ is exact symplectic with a strict twist.

**Lemma 2.** Let $`\mathcal C`$ be an invariant essential circle of four-periodic states with lifted total advance $`jP_0`$, $`j\in\{1,3\}`$. (a) $`\mathcal C`$ is a Lipschitz graph over the boundary, and induces an increasing Lipschitz lift $`f`$ with $`s\lt f(s)\lt s+P_0`$ and $`f^4(s)=s+jP_0`$. (b) Among all sequences $`s_0\lt \dots\lt s_4=s_0+jP_0`$ with $`s_i\lt s_{i+1}\lt s_i+P_0`$, the sum $`\sum L(s_i,s_{i+1})`$ is maximal exactly for the orbits of $`f`$. (c) The orbit of $`A`$ is $`A,Q,-A,-Q`$. For $`j=1`$ the polar angle from $`A`$ to $`Q`$ is in $`(0,\pi)`$. For $`j=3`$ it is in $`(\pi,2\pi)`$.

*Proof.* (a) $`\mathcal C`$ is compact in the open cylinder, so $`\delta_0\le t-s\le P_0-\delta_0`$ on it for some $`\delta_0\gt 0`$. Choose a smooth function $`h\gt 0`$ of $`(s,t)\in\mathbb R^2`$, invariant under $`(s,t)\mapsto(s+P_0,t+P_0)`$, equal to $`L_{12}`$ for $`\delta_0\le t-s\le P_0-\delta_0`$ and equal to $`1`$ outside $`0\lt t-s\lt P_0`$. Let $`\tilde L`$ solve $`\tilde L_{12}=h`$ with the values and first derivatives of $`L`$ on the line $`t=s+P_0/2`$. The characteristic triangle of a point of the strip $`\delta_0\le t-s\le P_0-\delta_0`$ stays in this strip, so $`\tilde L=L`$ there. By uniqueness $`\tilde L`$ has the periodicity of its data. Since $`h`$ is bounded below by a positive constant, $`t\mapsto\tilde L_1(s,t)`$ and $`s\mapsto\tilde L_2(s,t)`$ are increasing diffeomorphisms of $`\mathbb R`$. So $`r=\tilde L_1`$, $`r'=-\tilde L_2`$ (that is $`r=-p`$) defines an exact symplectic twist diffeomorphism of the full annulus, with generating function $`-\tilde L`$. It agrees with $`T`$ near $`\mathcal C`$. Birkhoff's theorem for exact conservative twist maps (Theorem 5.1.3 in arXiv:2308.06356) says that $`\mathcal C`$ is a Lipschitz graph. The map induced on the base is a homeomorphism of degree one with the stated lift. It is Lipschitz since $`T`$ is smooth.

(b) Let $`p(s)`$ be the graph, $`U'=p`$, and $`M(s,t)=L(s,t)+U(s)-U(t)`$. Then $`M_t(s,t)=L_2(s,t)-L_2(f^{-1}(t),t)`$ and both first arguments are in $`(t-P_0,t)`$. By $`L_{12}\gt 0`$ this is positive for $`t\lt f(s)`$ and negative for $`t\gt f(s)`$. So $`M(s,\cdot)`$ has its strict maximum at $`t=f(s)`$. The function $`s\mapsto M(s,f(s))`$ is Lipschitz and has derivative zero wherever $`f`$ is differentiable, as $`M_s=L_1+p=0`$ and $`M_t=0`$ on the graph. So the maximum is a constant $`\mu`$. $`U(s+P_0)-U(s)=c_U`$ is constant. Hence $`\sum L(s_i,s_{i+1})=\sum M(s_i,s_{i+1})+U(s_0+jP_0)-U(s_0)\le4\mu+jc_U`$, with equality exactly if $`s_{i+1}=f(s_i)`$ for all $`i`$.

(c) The rotation by $`\pi`$ maps $`\mathcal C`$ to an invariant circle with the same $`j`$ and lift $`\hat f(s)=f(s-P_0/2)+P_0/2`$. By (b) the orbits of $`f`$ and of $`\hat f`$ are the maximisers of the same problem, so $`f=\hat f`$. So $`g(s)=f^2(s)-jP_0/2`$ satisfies $`g(g(s))=f^4(s)-jP_0=s`$. An increasing involution is the identity, so $`f^2(s)=s+jP_0/2`$. As $`j`$ is odd, the third vertex is $`-A`$ and the fourth is $`-Q`$. If $`j=1`$ and $`f(s)-s\ge P_0/2`$, then $`f^2(s)\ge f(s)+P_0/2\ge s+P_0`$, a contradiction. If $`j=3`$ and $`f(s)-s\le P_0/2`$, then $`f^2(s)\le s+P_0`$, a contradiction. By central symmetry an advance of less than $`P_0/2`$ is a polar angle less than $`\pi`$. $`\square`$

## 2. Two envelopes, extrema, curvature (Lemmas 3 and 4)

For boundary points $`A,B`$ of polar angles $`\theta`$ and $`\theta+\pi/2+z`$, $`|z|\lt \pi/2`$, let $`x=|A|`$, $`y=|B|`$, $`u=|z|`$ (the offset),

```math
D=A\times B=xy\cos z,\quad p=xy\sin u,\quad S=H(x^2+y^2+2p)+H(x^2+y^2-2p),\quad F_\pm(x,y,z)=S\pm D .
```

$`F_\pm`$ is even in $`z`$. The four arcs $`A,B,-A,-B`$ have total action $`2F_-`$ and total advance $`P_0`$. The four arcs $`A,-B,-A,B`$ have total action $`2F_+`$ and total advance $`3P_0`$. Both statements follow from $`|B\mp A|^2=x^2+y^2\pm2xy\sin z`$ and $`A\times B=B\times(-A)=D`$.

From now on both circles exist. Lemma 2 gives constants $`C_\pm`$ with

```math
F_\pm\le C_\pm\ \text{ for all such pairs, and for each }A\text{ and each sign there is a }B\text{ with equality.}\tag{1}
```

The point $`B`$ is taken from the orbit of the circle with $`j=1`$ for the minus sign ($`B=Q`$) and from the circle with $`j=3`$ for the plus sign ($`B=-Q`$). We call it the minus contact and the plus contact of $`A`$. It depends continuously on $`A`$, and $`z`$ stays in a compact part of $`(-\pi/2,\pi/2)`$.

**Lemma 3.** Let $`r(\theta)`$ be the polar radius, $`b=\min r`$, $`a=\max r`$, and suppose $`a\gt b`$. (a) If $`r'=0`$ at $`A`$, then both contacts of $`A`$ are perpendicular to $`A`$ and $`r'=0`$ there. (b) $`r`$ has only the critical values $`a`$ and $`b`$. If $`r(\theta)=b`$, then $`r(\theta\pm\pi/2)=a`$, and conversely. $`C_\pm=2H(a^2+b^2)\pm ab`$. (c) At each plus contact $`D\ge ab`$ and $`S\le S_0:=2H(a^2+b^2)`$. (d) At a contact $`B`$ of $`A`$ (either sign) $`\partial F_\pm/\partial x\gt 0`$. (e) $`a\lt 1`$ and $`a^2+(1-b)^2\lt 1`$.

*Proof.* (a) Let $`\alpha,\beta`$ be the outgoing angles at $`A`$ and $`Q`$. The centre of a flight is $`X+Jv`$. With reflection, the preceding and the following centre at $`A`$ are $`A-\cos\alpha\,n_A\pm\sin\alpha\,v_A`$, and in the same way at $`Q`$. The following centre at $`A`$ is the preceding one at $`Q`$. The flight that arrives at $`A`$ starts at $`-Q`$. So its centre is minus the following centre at $`Q`$. This gives

```math
A-\cos\alpha\,n_A-\sin\alpha\,v_A=Q-\cos\beta\,n_Q+\sin\beta\,v_Q,\qquad A-\cos\alpha\,n_A+\sin\alpha\,v_A=-Q+\cos\beta\,n_Q+\sin\beta\,v_Q .
```

Half the sum and half the difference are $`A-\cos\alpha\,n_A=\sin\beta\,v_Q`$ and $`Q-\cos\beta\,n_Q=-\sin\alpha\,v_A`$. If $`r'=0`$ at $`A`$, then $`A`$ is parallel to $`n_A`$. As $`\sin\beta\gt 0`$, $`n_A`$ is parallel to $`v_Q`$, so $`n_A\perp n_Q`$. Then $`v_A`$ is parallel to $`n_Q`$ and the second relation shows that $`Q`$ is parallel to $`n_Q`$. So $`r'=0`$ at $`Q`$ and $`Q\perp A`$.

(b) By (a) and central symmetry both contacts of a critical point of radius $`x`$ have the same radius $`y=r(\theta+\pi/2)`$. So $`C_\pm=2H(x^2+y^2)\pm xy`$. This fixes $`xy`$ and, as $`H`$ is increasing on $`(0,4)`$, also $`x^2+y^2`$, hence the unordered pair $`\{x,y\}`$. The critical values $`a\ne b`$ occur, so the pair is $`\{a,b\}`$.

(c) Subtract $`F_-\le C_-=S_0-ab`$ from $`F_+=C_+=S_0+ab`$, and add.

(d) Let $`\xi=A/|A|`$. The derivative of the total action of the closed polygon when $`A`$ moves along $`\xi`$ and $`-A`$ along $`-\xi`$ is $`2\,\partial F_\pm/\partial x`$. By Lemma 1(c) the terms with $`J`$ cancel, and at each of the two vertices the derivative is $`(v_{in}-v_{out})\cdot\xi=2\sin\alpha\,n_A\cdot\xi\gt 0`$, because $`O`$ is inside.

(e) $`a\lt 1`$ is in Lemma 1. The disk $`\Delta_q`$ at a minimum $`q`$ has its centre at distance $`1-b`$ from $`O`$ on the opposite ray. The perpendicular boundary point of radius $`a`$ is strictly inside. $`\square`$

**Parameters.** Let

```math
K=\tfrac12(a^2+b^2)=1-c,\quad c=\cos m_0,\ \ s_n=\sin m_0,\quad d=\frac{a^2-b^2}{a^2+b^2}=\kappa c,\quad k=\sqrt{1-d^2},\quad \tau=\tan\tfrac{m_0}2=\frac{s_n}{1+c}.
```

So $`m_0\in(0,\pi/2)`$, $`a^2=K(1+d)`$, $`b^2=K(1-d)`$, $`ab=D_0:=Kk`$, $`K=s_n\tau`$, $`s_n^2=K(1+c)`$. By Lemma 3(e), $`2K\lt 2b`$, so $`K\lt 1-d`$, which is $`d\lt c`$. So **$`0\lt \kappa\lt 1`$**. The case $`\kappa=0`$ is the circle. Every noncircular table has parameters in the open square $`(m_0,\kappa)\in(0,\pi/2)\times(0,1)`$.

**Half arcs.** For a pair with $`D\gt 0`$ let $`m_1\le m_2`$ be the lengths of the arcs with chords$`^2`$ $`x^2+y^2-2p`$ and $`x^2+y^2+2p`$, and $`m=(m_1+m_2)/2`$, $`n=(m_2-m_1)/2`$, $`g=\cos n`$. Since chord$`^2=2-2\cos m_i`$ and $`H=\frac12(m_i+\sin m_i)`$,

```math
\tfrac12(x^2+y^2)=1-g\cos m,\qquad p=\sin m\sin n,\qquad S=m+g\sin m .\tag{2}
```

Let $`G=g-\cos m`$, $`\sigma=\frac12(x^2+y^2)-K=c-g\cos m`$, $`e=\frac12(x^2-y^2)`$. Then $`G\ge0`$ because $`n\le m`$, and

```math
G^2=(K+\sigma)^2-p^2=D^2+e^2,\qquad \sin^2m-x^2=G\cos m-e,\qquad \sin^2m-y^2=G\cos m+e,\tag{3}
```

```math
(\sin^2m-x^2)(\sin^2m-y^2)=D^2-G^2\sin^2m .\tag{4}
```

*Proof.* $`(1-g\cos m)^2-(1-\cos^2m)(1-g^2)=(g-\cos m)^2`$ and $`x^2y^2=D^2+p^2`$ give the first. $`x^2=1-g\cos m+e`$ gives $`\sin^2m-x^2=\cos m(g-\cos m)-e`$. The product is $`G^2\cos^2m-e^2=G^2-e^2-G^2\sin^2m`$. $`\square`$

At the pair $`(a,b)`$ with $`z=0`$: $`n=0`$, $`m=m_0`$, $`S_0=m_0+s_n`$, $`C_\pm=S_0\pm D_0`$.

**Monotonicity.** For fixed $`x,y`$ the function $`F_-`$ depends on $`D\gt 0`$ only, and

```math
\frac{dF_-}{dD}=\frac{D}{G\sin m}-1,\qquad\text{so } F_- \text{ is nondecreasing in } D \text{ on } [D_1,\sqrt{x^2y^2}]\text{ if }\sin^2m\ge\max(x^2,y^2)\text{ at }D_1 .\tag{5}
```

*Proof.* From (2), $`dS=(dG+\cos m\,d\sigma)/\sin m`$. (Insert $`dG=dg+\sin m\,dm`$, $`d\sigma=-\cos m\,dg+g\sin m\,dm`$.) Here $`d\sigma=0`$ and $`G\,dG=D\,dD`$. As $`D`$ grows, $`G`$ grows and $`g\cos m=1-\frac12(x^2+y^2)\gt 0`$ is fixed, so $`g`$ grows, $`\cos m\gt 0`$ decreases and $`\sin m`$ grows. So the condition persists, and by (4) $`D\ge G\sin m`$. $`\square`$

**Lemma 4.** Let $`r(\theta_0)=b`$ and $`\alpha=r''(\theta_0)`$, $`\beta=r''(\theta_0+\pi/2)`$. Then either $`\alpha=0`$, or $`\alpha=bd`$ and $`\beta=-ad`$. In both cases $`\alpha\lt b(a^2-b^2)/a^2`$.

*Proof.* Let $`\Phi_\pm(s,t)=F_\pm(r(\theta_0+s),r(\theta_0+\pi/2+t),t-s)-C_\pm\le0`$, with equality at $`(0,0)`$. The gradient vanishes there. By (1) and Lemma 3(a) there is a continuous $`t(s)`$ with $`t(0)=0`$ and $`\Phi_\pm(s,t(s))=0`$. So the Hessian is negative semidefinite and not definite, and its determinant is zero. At $`z=0`$, using (2), $`H'=1/(4\tau)`$ and $`H''=-1/(16\sin^2(m_0/2)\sin m_0)=-1/(8Ks_n)`$ at $`u=2K`$,

```math
\partial_xF_\pm=\tfrac b\tau\pm a,\qquad \partial_yF_\pm=\tfrac a\tau\pm b,\qquad \partial_z^2F_\pm=8a^2b^2H''\mp ab=-ab\,\gamma_\pm,\quad \gamma_\pm=\tfrac k{s_n}\pm1 .
```

$`\gamma_-\gt 0`$ since $`k^2-s_n^2=c^2(1-\kappa^2)\gt 0`$. With $`P_\pm=\alpha\,\partial_xF_\pm`$ and $`Q_\pm=\beta\,\partial_yF_\pm`$ the Hessian is 
```math
\begin{pmatrix}P-ab\gamma&ab\gamma\\ab\gamma&Q-ab\gamma\end{pmatrix},
```
so $`PQ=ab\gamma(P+Q)`$ for both signs. Let $`\alpha\ne0`$, so $`\alpha\gt 0`$ and $`P_+\gt 0`$. The plus equation then gives $`Q_+\ne0`$, so $`\beta\ne0`$. $`\partial_yF_-\gt 0`$ because $`a\gt b`$ and $`\tau\lt 1`$, so $`Q_-\ne0`$. If $`P_-`$ were zero, the minus equation would give $`Q_-=0`$. So all are nonzero and

```math
\frac1{\alpha\,\partial_xF_\pm}+\frac1{\beta\,\partial_yF_\pm}=\frac1{ab\gamma_\pm}.
```

This linear system for $`1/\alpha,1/\beta`$ is regular, because $`(\frac b\tau-a)(\frac a\tau+b)-(\frac b\tau+a)(\frac a\tau-b)=2(b^2-a^2)/\tau\ne0`$. Its solution is $`1/\alpha=1/(bd)`$, $`1/\beta=-1/(ad)`$. Indeed

```math
\frac1{bd(\frac b\tau\pm a)}-\frac1{ad(\frac a\tau\pm b)}=\frac{a^2-b^2}{\tau abd(\frac b\tau\pm a)(\frac a\tau\pm b)}=\frac{2K}{ab\left(ab\frac{1+\tau^2}{\tau}\pm2K\right)}=\frac1{ab(\frac k{s_n}\pm1)},
```

where $`a^2-b^2=2Kd`$, $`(1+\tau^2)/\tau=2/s_n`$ and $`ab=Kk`$ were used. Finally $`b(a^2-b^2)/a^2=2bd/(1+d)\gt bd`$, because $`d\lt 1`$. $`\square`$

## 3. The plus contact equation (Lemmas 5, 6 and 7)

Fix $`(m_0,\kappa)`$ and a radius $`x`$ with $`x^2=K(1+dX)`$, $`X\in[-1,1]`$. Let $`q=1-X^2`$ and $`\epsilon=\kappa dq`$. For a pair with first radius $`x`$ and $`D\gt 0`$ write

```math
1-g=K\epsilon N,\qquad m-m_0=\tau\epsilon M,\qquad w=N(1-\kappa X).
```

**Lemma 5.** Let $`\mu=m-m_0`$, $`\mathrm{DD}=\frac{c-\cos m}{K\epsilon M}`$, $`\mathrm{DS}=\frac{\sin m-s_n}{\mu}`$ and define

```math
\Sigma=cN+gM\,\mathrm{DD},\quad Q=N-M\,\mathrm{DD},\quad T=c-2Q+2dX\Sigma-\epsilon(\Sigma^2-Q^2).
```

Then $`\sigma=K\epsilon\Sigma`$, $`G=K(1-\epsilon Q)`$, $`D^2=K^2(k^2+\epsilon T)`$, $`y^2=K(1+dY)`$ with $`Y=-X+2\kappa q\Sigma`$, and

```math
p=K\kappa\sqrt q\,\chi,\qquad \chi=\tfrac{\sin m}{s_n}\sqrt{Nc(1+c)(1+g)} .
```

The pair satisfies $`F_+=C_+`$ exactly if

```math
M(1+\mathrm{DS})=N s_n^2\,\frac{\sin m}{s_n}-\frac{s_n\,T}{D/K+k}.\tag{6}
```

The quotients are the entire functions $`\mathrm{DD}=[\cos\frac\mu2+\frac{c\varrho}2\mathrm{sc}]\,\mathrm{sc}`$, $`\mathrm{DS}=[c\cos\frac\mu2-\frac{s_n^2\varrho}2\mathrm{sc}]\,\mathrm{sc}`$ with $`\mathrm{sc}=\frac{\sin(\mu/2)}{\mu/2}`$ and $`\varrho=\epsilon M/(1+c)`$, $`\mu=s_n\varrho`$.

*Proof.* $`c-\cos m=c(1-\cos\mu)+s_n\sin\mu=2\sin\frac\mu2(c\sin\frac\mu2+s_n\cos\frac\mu2)`$ and $`\mu s_n=s_n^2\epsilon M/(1+c)=K\epsilon M`$ give DD. $`\sin m-s_n=2\sin\frac\mu2(c\cos\frac\mu2-s_n\sin\frac\mu2)`$ gives DS. Then $`\sigma=c-g\cos m=c(1-g)+g(c-\cos m)=K\epsilon\Sigma`$ and $`G=(1-c)-(1-g)+(c-\cos m)=K(1-\epsilon Q)`$. $`e=x^2-K-\sigma=K(dX-\epsilon\Sigma)`$ and $`D^2=G^2-e^2`$ give $`D^2/K^2=1-d^2X^2-2\epsilon Q+2dX\epsilon\Sigma-\epsilon^2(\Sigma^2-Q^2)`$. As $`1-d^2X^2=k^2+d^2q=k^2+c\epsilon`$, this is $`k^2+\epsilon T`$. $`y^2=2(K+\sigma)-x^2`$ gives $`Y`$. $`p^2=\sin^2m(1-g)(1+g)`$ with $`1-g=K\kappa^2cqN`$ and $`s_n^2=K(1+c)`$ gives $`\chi`$. Finally $`F_+-C_+=\mu+(\sin m-s_n)-(1-g)\sin m+(D-D_0)`$ with $`D-D_0=K\epsilon T/(D/K+k)`$. Divide by $`\tau\epsilon`$ and use $`K/\tau=s_n`$. $`\square`$

The program also uses the equal forms $`T=(1-2w)-K-2w\frac{\kappa X s_n^2}{1-\kappa X}+2M\mathrm{DD}(1+gdX)-\epsilon(\Sigma-Q)(\Sigma+Q)`$, from $`2N(1-\kappa X)=2w`$ and $`c^2=1-s_n^2`$, and $`\Sigma-Q=(1+g)M\mathrm{DD}-KN`$.

By Lemma 3(c) every plus contact has $`T\ge0`$. The **clipped equation** is (6) with $`T`$ replaced by $`T^+=\max(T,0)`$ and $`D/K`$ by $`\sqrt{k^2+\epsilon T^+}`$. It is the equation $`m+g\sin m+\max(D,D_0)=S_0+D_0`$, where $`D:=0`$ if $`G^2-e^2\lt 0`$. Both equations have the same solutions with $`T\ge0`$.

**Lemma 6.** For fixed $`x`$ and $`g=\cos n\in[0,1]`$ the function $`\Psi(m)=m+g\sin m+\max(D,D_0)`$ is strictly increasing on $`\{m\in[n,\pi]\}`$. So the clipped equation has at most one root with $`\sin m\gt 0`$ and $`G\gt 0`$. If a plus contact with $`N=N_c`$ exists, then for each $`N\in[0,N_c]`$ there is exactly one such root $`m(N)`$ in $`[n,\pi]`$, and it is continuous in $`N`$.

*Proof.* The derivative of $`m+g\sin m`$ is $`1+g\cos m\gt 0`$ for $`m\lt \pi`$. Where $`D\gt D_0`$, differentiate $`D^2=G^2-e^2`$ with $`G_m=\sin m`$, $`e_m=-g\sin m`$. This gives $`D\,D_m=\sin m\,(G+ge)\ge0`$, since $`|e|\lt G`$ and $`g\le1`$. For $`m\in(0,\pi)`$ and $`n\in[0,\pi/2]`$, $`G\gt 0`$ means $`m\gt n`$. For existence, at $`m=\pi`$ we have $`\Psi\ge\pi+D_0\gt S_0+D_0`$, because $`S_0\lt \frac\pi2+1\lt \pi`$. At $`m=n`$, $`G=0`$, so $`\Psi(n)=n+\frac12\sin2n+D_0`$. The contact has $`m_c\gt n_c`$ (because $`G_c\ge D_c\gt 0`$), so $`S_0\ge S_c\gt n_c+\frac12\sin2n_c\ge n+\frac12\sin2n`$ for $`n\le n_c`$. Continuity follows from strict monotonicity. $`\square`$

**Lemma 7 (range of contacts).** Let $`w_f\gt 0`$ and let the clipped root at $`w=w_f`$ exist with $`T\lt 0`$, $`G\gt 0`$, $`\sin m\gt 0`$. Then every plus contact at this $`x`$ has $`w\lt w_f`$. This holds with $`w_f=0.54`$ for all $`(c,\kappa,X)`$ with $`\kappa X\le0.8`$.

*Proof.* Let $`N_f=w_f/(1-\kappa X)`$ and suppose there is a plus contact with $`N_c\ge N_f`$. Then $`N_c\gt N_f`$ by uniqueness, and $`m(N)`$, $`T(N)`$ are continuous on $`[N_f,N_c]`$ by Lemma 6, with $`T(N_f)\lt 0\le T(N_c)`$. Let $`N_1`$ be the first zero of $`T`$ after $`N_f`$.

*Curve $`S=S_0`$.* Where $`T\lt 0`$ the root satisfies $`m+g\sin m=S_0`$. So $`m'=dm/dg=-\sin m/(1+g\cos m)\lt 0`$, which means that $`m`$ strictly increases with $`N`$. Along this curve, by $`D^2=G^2-e^2`$, $`dG=dg+\sin m\,dm`$, $`de=\cos m\,dg-g\sin m\,dm`$,

```math
\tfrac12\frac{dD^2}{dg}=G-e\cos m-\frac{\sin^2m\,(G+ge)}{1+g\cos m}=\frac{(G\cos m-e)(g+\cos m)}{1+g\cos m}.\tag{7}
```

*Case $`m(N_1)\lt \pi/2`$.* $`S_0=m+g\sin m\le m+\sin m`$ gives $`m(N_1)\ge m_0`$. So $`\sin m\ge s_n\gt a\ge x`$ (as $`s_n^2=K(1+c)\gt K(1+d)`$), and by (3) $`G\cos m-e=\sin^2m-x^2\gt 0`$. Also $`g\ge g_c\ge0`$. So (7) is positive at $`N_1`$, and $`D^2`$ strictly decreases with $`N`$ there. But $`D^2\lt D_0^2`$ just before $`N_1`$, a contradiction.

*Case $`m(N_1)\ge\pi/2`$.* At the contact $`1-g_c\cos m_c=\frac12(x^2+y^2)\lt 1`$, so $`m_c\lt \pi/2`$. Let $`N_2\lt N_c`$ be the last point with $`m(N_2)=\pi/2`$. If $`T(N_2)\lt 0`$, then $`m`$ strictly increases at $`N_2`$, so $`m\gt \pi/2`$ just after $`N_2`$, a contradiction. If $`T(N_2)\ge0`$, then $`D\ge D_0`$ and $`S\le S_0`$ there. With $`m=\pi/2`$ this gives $`D_0\le D\le G=g\le S_0-\frac\pi2=\cos i-i`$, where $`i=\frac\pi2-m_0\in(0,\frac\pi2)`$. But $`k^2\gt 1-c^2`$, so $`D_0=Kk\gt (1-\sin i)\cos i`$. So $`i\lt \sin i\cos i`$, which is false.

The last statement of the lemma is the inequality $`T/c\lt 0`$ at $`w=0.54`$. It is proved by the program (Claim 2). There the root is computed for $`T^+=0`$, that is on the curve $`S=S_0`$. If $`T\lt 0`$ at this root, it is the clipped root. Writing $`M=NR`$, $`\varrho=c\varrho_1`$, $`\sin m/s_n=1+c\,\mathsf e`$, $`\mathrm{DD}=1+c\,\mathsf f`$, $`\mathrm{DS}=c\,\mathsf s`$, equation (6) is $`R=s_n^2(1+c\mathsf e)/(1+c\mathsf s)`$ and $`Q=cN\frac{\mathsf s+c-s_n^2(\mathsf e+\mathsf f+c\mathsf e\mathsf f)}{1+c\mathsf s}`$. So $`T/c=1-2Q/c+2\kappa X\Sigma-\kappa^2q(\Sigma^2-Q^2)`$ is regular at $`c=0`$. $`\square`$

## 4. The exact value of $`F_-`$ against the maximum (Lemma 8)

Let $`\lambda=1-\kappa`$. Consider the pair of a boundary point of radius $`a`$ and a point of radius $`y\in[b,a]`$, $`y^2=K(1-d+2d\eta)`$, $`\eta\in[0,1]`$, with determinant $`D'=K\delta'\gt 0`$. Let $`m',g',G'`$ be its quantities in (2) and

```math
\Gamma=G'/K=\sqrt{d^2(1-\eta)^2+\delta'^2},\quad g'=\tfrac12\Big(K\Gamma+\sqrt{K^2\Gamma^2+4c(1-K\kappa\eta)}\Big),\quad \cos m'=c\,\frac{1-K\kappa\eta}{g'},
```

```math
\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\delta'^2-(1-d-\kappa\eta K)\,(d(1-\eta)+1-\kappa\eta)}{(\Gamma+1-\kappa\eta)(1+c/g')\,g'},\qquad \mathcal Q=\frac{2(1-\kappa\eta)-\lambda+c\omega}{\delta'+\Gamma\sin m'} .
```

**Lemma 8.** $`\sin^2m'=s_n^2+c^2K\omega`$, $`\sin^2m'-a^2=Kc(\lambda+c\omega)`$, $`\sin^2m'-y^2=Kc(2(1-\kappa\eta)-\lambda+c\omega)`$, and

```math
\frac{s_n}{Kc^2}\,(F_--C_-)\ \ge\ \lambda\,s_n\Big(\frac{1+\kappa}{k+s_n}-\mathcal Q\Big)+c\,\omega\Big(\mathcal A-s_n\mathcal Q\Big),\qquad \mathcal A=\frac14\sum_{j=1}^4\sqrt{\frac{1-K\omega j/4}{1+\frac{c^2}{1+c}\omega j/4}} .
```

*Proof.* $`e'=\frac12(a^2-y^2)=Kd(1-\eta)`$ gives $`\Gamma`$. $`\sigma'=K\kappa c\eta`$, so $`g'\cos m'=c-\sigma'=c(1-K\kappa\eta)`$. With $`G'=g'-\cos m'`$ this is a quadratic equation for $`g'`$, whose positive root is given. Let $`1-g'=K\nu`$ and $`\hat\delta=\kappa\eta-\nu`$. Then $`g'-(1-K\kappa\eta)=K\hat\delta`$, so $`c-\cos m'=cK\hat\delta/g'`$ and $`\sin^2m'-s_n^2=(c-\cos m')(c+\cos m')=c^2K\omega`$ with $`\omega=(1+\frac{1-K\kappa\eta}{g'})\hat\delta/g'`$. Next $`K\Gamma=g'-c(1-K\kappa\eta)/g'`$ and $`K(1-\kappa\eta)=(1-K\kappa\eta)-c`$ give $`\Gamma-(1-\kappa\eta)=\hat\delta(1+c/g')`$. Multiply by $`\Gamma+(1-\kappa\eta)`$ and use $`d(1-\eta)-(1-\kappa\eta)=-(1-d-\kappa\eta K)`$. This is the stated $`\omega`$. The two differences follow from $`s_n^2=K(1+c)`$, $`a^2=K(1+\kappa c)`$ and the formula for $`y^2`$.

Let $`\Lambda(m)=m+\frac12\sin2m`$. From $`g'=G'+\cos m'`$ and (4), $`F_-=\Lambda(m')+G'\sin m'-D'=\Lambda(m')-\frac{(\sin^2m'-a^2)(\sin^2m'-y^2)}{D'+G'\sin m'}`$. For the pair $`(a,b)`$, $`C_-=\Lambda(m_0)-\frac{K^2c^2\lambda(1+\kappa)}{K(k+s_n)}`$. So

```math
\frac{F_--C_-}{Kc^2}=\frac{\Lambda(m')-\Lambda(m_0)}{Kc^2}+\frac{\lambda(1+\kappa)}{k+s_n}-(\lambda+c\omega)\mathcal Q .
```

With $`\zeta=\sin^2m`$, $`d\Lambda=2\cos^2m\,dm=\sqrt{(1-\zeta)/\zeta}\,d\zeta`$ on $`(0,\pi/2]`$. Substituting $`\zeta=s_n^2+c^2K\omega t`$ gives $`1-\zeta=c^2(1-K\omega t)`$, $`\zeta=s_n^2(1+\frac{c^2}{1+c}\omega t)`$ and

```math
\frac{s_n(\Lambda(m')-\Lambda(m_0))}{Kc^3}=\omega\int_0^1\sqrt{\frac{1-K\omega t}{1+\frac{c^2}{1+c}\omega t}}\,dt\ \ge\ \omega\mathcal A .
```

If $`\omega\gt 0`$ the integrand decreases in $`t`$ and the right Riemann sum is a lower bound. If $`\omega\lt 0`$ it increases, the sum is an upper bound, and the factor $`\omega`$ reverses the inequality. $`\square`$

## 5. Two steps through an intermediate point (Lemma 9)

**Lemma 9.** Fix $`(m_0,\kappa)`$. Suppose there are $`X_1\in(-1,1)`$ and $`\vartheta\in(0,\pi/2)`$ such that, with $`x_1^2=K(1+dX_1)`$,

1. the pair of radii $`a,x_1`$ with $`D'=ax_1\sin\vartheta`$ has $`F_-\gt C_-`$ and $`\sin m'\ge a`$,
2. for every pair of radii $`x_1`$ and $`y`$ with offset $`u`$ that satisfies (6), $`T\ge0`$ and $`b\le y\le a`$, the pair of radii $`a,y`$ with $`D'=ay\cos(u+\vartheta)`$ has $`D'\gt 0`$, $`F_-\gt C_-`$ and $`\sin m'\ge a`$.

Then no noncircular table with these parameters has both circles.

*Proof.* Let $`r(0)=b`$, so $`r(\pi/2)=a`$. Let $`M_*`$ be the boundary point at angle $`\pi/2`$. Choose $`\theta_1\in(0,\pi/2)`$ with $`r(\theta_1)=x_1`$ and call this point $`A_1`$. Seen from $`M_*`$ the pair $`(M_*,A_1)`$ has offset $`\theta_1`$ (rotate $`A_1`$ by $`\pi`$, which changes nothing), so its determinant is $`ax_1\cos\theta_1`$. If $`\theta_1\le\pi/2-\vartheta`$, this is at least $`ax_1\sin\vartheta`$. By (5) and condition 1, $`F_-\gt C_-`$, which contradicts (1). So $`\frac\pi2-\theta_1\lt \vartheta`$.

Let $`B`$ be the plus contact of $`A_1`$, at angle $`\theta_1+\frac\pi2+z`$, $`|z|=u`$. By Lemmas 3(c) and 5 it is one of the pairs in condition 2. So $`u+\vartheta\lt \pi/2`$. The angle from $`M_*`$ to $`B`$ is $`\theta_1+z`$, which is positive since $`\theta_1\gt \frac\pi2-\vartheta\gt u`$, and less than $`\pi`$. So the offset of $`(M_*,B)`$ is $`|z-(\frac\pi2-\theta_1)|\lt u+\vartheta`$. Its determinant is larger than $`D'=ay\cos(u+\vartheta)\gt 0`$. By (5) and condition 2, $`F_-\gt C_-`$ for this pair, which contradicts (1). $`\square`$

In terms of Lemma 5, in condition 2, $`\eta=\frac12(1-X_1)+\kappa q\Sigma`$ and $`D'=\frac a{x_1}(D\cos\vartheta-p\sin\vartheta)`$. In condition 1, $`\eta=\frac12(1+X_1)`$. For accuracy the program uses $`1-\eta=\frac{1+X}2\big(1-(1-\frac\lambda{1-\kappa X})2w\big)+\kappa q(N-\Sigma)`$, which follows from $`\kappa qN=\kappa(1-X)(1+X)\frac w{1-\kappa X}`$ and $`\frac{\kappa(1-X)}{1-\kappa X}=1-\frac\lambda{1-\kappa X}`$, and $`N-\Sigma=KN-gM\mathrm{DD}`$. The condition $`\sin m'\ge a`$ is $`\lambda+c\omega\ge0`$ by Lemma 8.

## 6. Comparison with the ellipse (Lemma 10)

Let $`E`$ be the ellipse with semi-axes $`b`$ (at polar angle $`0`$) and $`a`$. Its arc in the first quadrant is $`E(t)=(b\cos t,a\sin t)`$, $`|E(t)|^2=K(1-d\cos2t)`$. For a point of radius $`x`$, $`X=-\cos2t`$. The conjugate vector is $`E'(t)`$ and $`E(t)\cdot E'(t)=Kd\sqrt q`$, $`E(t)\times E'(t)=ab=Kk`$, $`E(t+h)=\cos h\,E(t)+\sin h\,E'(t)`$. A step $`h`$ with $`\tan h=\kappa\sqrt q\,\mathsf h`$, $`\mathsf h=\frac1{\kappa(1+X)+\varpi}`$, $`\varpi\ge0`$, stays in the first quadrant, because $`\tan h\le\sqrt q/(1+X)=\cot t`$.

Now let $`A`$ be any point of radius $`x`$ and $`B`$ a plus contact of $`A`$ with $`z=-u`$. Put $`A'=\cos h\,A+\sin h\,A^*`$, where $`A^*`$ is the vector with $`A\cdot A^*=Kd\sqrt q`$ and $`A\times A^*=Kk`$. Let $`x'=|A'|`$, let $`\Delta\gt 0`$ be the angle from $`A`$ to $`A'`$, and $`D_1=A'\times B`$.

**Lemma 10.** Fix $`(m_0,\kappa)`$. Suppose that for each $`X\in(-1,1)`$ and each solution of (6) with $`T\ge0`$ there is $`\varpi\ge0`$ such that $`D_1\gt 0`$, $`\sin m'\ge\max(x',y)`$ and $`F_-\gt C_-`$ for the pair $`(A',B)`$, where $`m'`$ is the half sum (2) of this pair. Then no noncircular table with these parameters has both circles.

*Proof.* Since $`r`$ is not constant, there is an angle, which we call $`0`$, with $`r(0)=b`$ and $`r\gt b`$ on some interval $`(0,\varepsilon)`$. Let $`\Theta`$ be the first angle after $`0`$ with $`r=a`$. By Lemma 3(b) $`\Theta\le\pi/2`$, and $`r'\ne0`$ on $`(0,\Theta)`$, because the critical values are only $`a,b`$, $`r\lt a`$ there, and a return to $`b`$ would need an interior local maximum of value in $`(b,a)`$. So $`r`$ increases strictly from $`b`$ to $`a`$ on $`[0,\Theta]`$, with $`r'\gt 0`$ inside. Let $`\theta_c(x)`$ be the inverse function, $`\theta_E(x)`$ the corresponding function for $`E`$, and $`\varphi=\theta_c-\theta_E`$ on $`[b,a]`$. $`\varphi`$ is continuous, $`\varphi(b)=0`$ and $`\varphi(a)=\Theta-\frac\pi2\le0`$.

*$`\varphi\gt 0`$ near $`b`$.* The polar radius of $`E`$ at the angle $`0`$ has second derivative $`b(a^2-b^2)/a^2`$. By Lemma 4 $`r''(0)`$ is smaller. So $`r\lt r_E`$ for small positive angles, and $`\theta_c\gt \theta_E`$ for $`x`$ near $`b`$.

So $`\varphi`$ has a positive maximum at some $`x\in(b,a)`$. Let $`A`$ be the boundary point at the angle $`\theta_c(x)`$, where $`r'\gt 0`$, and $`B`$ its plus contact. The derivative of $`F_+`$ in the angle of $`A`$ vanishes, so $`\partial_xF_+\,r'=\partial_zF_+`$. By Lemma 3(d) $`\partial_zF_+\gt 0`$. But $`\partial_zF_+=2xy\cos z\,(H'(x^2+y^2+2xy\sin z)-H'(x^2+y^2-2xy\sin z))-xy\sin z`$ has the sign of $`-z`$, as $`H'`$ is decreasing. So $`z=-u\lt 0`$. Take $`A'`$ as above. Seen on $`E`$, the point $`A'`$ lies later on the first quadrant arc, where the radius increases from $`b`$ to $`a`$. So $`x\lt x'\le a`$ and $`\theta_E(x')=\theta_E(x)+\Delta`$. By the choice of $`x`$, $`\theta_c(x')-\theta_c(x)\le\theta_E(x')-\theta_E(x)=\Delta`$. So the boundary point $`A''`$ of radius $`x'`$ at the angle $`\theta_c(x')`$ is ahead of $`A`$ by $`\Delta'\in(0,\Delta]`$. The offset of $`(A'',B)`$ is $`u+\Delta'\le u+\Delta\lt \frac\pi2`$, where the last step is $`D_1\gt 0`$. So the determinant of $`(A'',B)`$ is at least $`D_1`$. By (5), $`F_-\gt C_-`$ for $`(A'',B)`$, which contradicts (1). $`\square`$

**The normalised form.** With $`q\gt 0`$ and the notation of Lemma 5 let

```math
h_1=\frac{\mathsf h(1-X\kappa\mathsf h)}{1+\kappa^2\mathsf h^2q},\quad \bar s=h_1+\Sigma,\quad \bar r=h_1-\Sigma,\quad \mathsf P=\frac{\big(\chi+\mathsf h\frac{\epsilon\chi+kD/K}{1+dX}\big)^2}{1+\kappa^2\mathsf h^2q},\quad \bar e=2X\kappa\bar r+\kappa^2q\bar r^2-1,
```

```math
\bar G=\sqrt{(1+\epsilon\bar s)^2-\kappa^2q\mathsf P},\quad \bar\gamma=\frac{2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P}{\bar G+1},\quad \bar D=\sqrt{\bar G^2-d^2(1+q\bar e)}.
```

Then $`x'^2=K(1+d(X+2\kappa qh_1))`$, $`\sigma'=K\epsilon\bar s`$, $`e'=Kd(X+\kappa q\bar r)`$, $`A'\cdot B=K\kappa\sqrt{q\mathsf P}`$ in absolute value, $`G'=K\bar G=K(1+\kappa^2q\bar\gamma)`$, $`D_1=K\bar D`$. *Proof.* We go through the formulas one by one. Put $`\mathsf t=\tan h=\kappa\sqrt q\,\mathsf h`$, so $`\cos^2h=1/(1+\kappa^2\mathsf h^2q)`$.

(i) *Radius of $`A'`$.* $`|A^*|^2=\frac{(A\cdot A^*)^2+(A\times A^*)^2}{x^2}=\frac{K^2(d^2q+k^2)}{K(1+dX)}=K(1-dX)`$, since $`d^2q+k^2=1-d^2X^2`$. So

```math
x'^2=\cos^2h\,[K(1+dX)+2\mathsf tKd\sqrt q+\mathsf t^2K(1-dX)]=K\big(1+d\,\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]\big).
```

Here $`\cos^2h\,[X(1-\mathsf t^2)+2\mathsf t\sqrt q]=X+\cos^2h\,(2\mathsf t\sqrt q-2X\mathsf t^2)=X+2\kappa q\cos^2h\,\mathsf h(1-X\kappa\mathsf h)=X+2\kappa qh_1`$.

(ii) *$`\sigma'`$ and $`e'`$.* By Lemma 5, $`y^2=K(1+d(-X+2\kappa q\Sigma))`$. Half the sum of $`x'^2`$ and $`y^2`$ is $`K+Kd\kappa q(h_1+\Sigma)=K+K\epsilon\bar s`$, and half the difference is $`Kd(X+\kappa q(h_1-\Sigma))=Kd(X+\kappa q\bar r)`$. Also $`(X+\kappa q\bar r)^2=X^2+q(2X\kappa\bar r+\kappa^2q\bar r^2)=1+q\bar e`$, because $`X^2=1-q`$.

(iii) *The products with $`B`$.* In the basis $`A,JA`$ we have $`A^*=(Kd\sqrt q\,A+Kk\,JA)/x^2`$. With $`A\cdot B=p`$, $`A\times B=JA\cdot B=D`$ and $`JA\times B=-A\cdot B=-p`$ this gives $`A^*\cdot B=(Kd\sqrt q\,p+KkD)/x^2`$ and $`A^*\times B=(Kd\sqrt q\,D-Kk\,p)/x^2`$. Insert $`p=K\kappa\sqrt q\,\chi`$ and $`x^2=K(1+dX)`$. Then

```math
\frac{A'\cdot B}{\cos h}=p+\mathsf t\,A^*\cdot B=K\kappa\sqrt q\Big(\chi+\mathsf h\,\frac{\kappa dq\,\chi+kD/K}{1+dX}\Big),
```

With $`\kappa dq=\epsilon`$ and $`\cos^2h=1/(1+\kappa^2\mathsf h^2q)`$ this gives $`(A'\cdot B)^2=K^2\kappa^2q\,\mathsf P`$.

(iv) *$`G'`$ and $`D_1`$.* By (3), $`G'^2=(K+\sigma')^2-(A'\cdot B)^2=K^2[(1+\epsilon\bar s)^2-\kappa^2q\mathsf P]=K^2\bar G^2`$ and $`D_1^2=G'^2-e'^2=K^2[\bar G^2-d^2(1+q\bar e)]=K^2\bar D^2`$. Since $`\epsilon=\kappa^2qc`$, $`\bar G^2-1=\kappa^2q(2c\bar s+\kappa^2c^2q\bar s^2-\mathsf P)`$. Division by $`\bar G+1`$ gives $`\bar G=1+\kappa^2q\bar\gamma`$.

(v) *Sign of $`D_1`$.* The second product in (iii) gives $`\frac{D_1}{\cos h}=D+\mathsf t\,A^*\times B`$. This is

```math
\frac{D_1}{K\cos h}=\frac DK\Big(1+\frac{\epsilon\mathsf h}{1+dX}\Big)-\frac{\kappa^2q\mathsf hk\chi}{1+dX}.
```

The program proves that the right side is positive. $`\square`$

Let $`m'=m_0+\mu'`$. The identity

```math
S'-S_0=\frac{(G'-K)+c\sigma'}{s_n}-\frac{(1-\cos\mu')(g'+c)}{s_n}+(\mu'-\sin\mu')\tag{8}
```

holds. *Proof.* Multiply by $`s_n`$ and insert $`G'-K=g'-\cos m'-1+c`$ and $`c\sigma'=c^2-cg'\cos m'`$. With $`c\cos\mu'-s_n\sin\mu'=\cos m'`$ the right side becomes $`s_n\mu'-s_n^2+g'(\cos\mu'-c\cos m')`$, and $`\cos\mu'-c\cos m'=s_n\sin m'`$. $`\square`$

Furthermore $`\bar D^2-k^2=(\bar G^2-1)-d^2q\bar e=\kappa^2q[\bar\gamma(\bar G+1)-c^2\bar e]`$, so $`\bar D-k=\kappa^2q\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}`$. Insert this and (8) into $`F_--C_-=(S'-S_0)-(D_1-D_0)`$ and multiply by $`s_n/(Kc^2\kappa^2q)`$. The first term of (8) gives $`\frac{K\kappa^2q\bar\gamma+cK\epsilon\bar s}{Kc^2\kappa^2q}=\frac{\bar\gamma}{c^2}+\bar s`$. The determinants give $`-\frac{s_n}{c^2}\cdot\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}=-\frac{s_n\bar\gamma}{c^2}+s_n\bar R`$ with $`\bar R`$ as below. Finally $`\frac{\bar\gamma(1-s_n)}{c^2}=\frac{\bar\gamma}{1+s_n}`$. So

```math
\frac{s_n(F_--C_-)}{Kc^2\kappa^2q}=\frac{\bar\gamma}{1+s_n}+s_n\bar R+\bar s-E_1+E_2,\qquad \bar R=\frac{\bar\gamma(\bar D+k-\bar G-1)+c^2\bar e}{c^2(\bar D+k)},
```

where $`E_1`$, $`E_2`$ come from the last two terms of (8). Since $`(\bar G+\bar D)(\bar D-\bar G)=-\kappa^2c^2(1+q\bar e)`$, $`(k-1)(k+1)=-\kappa^2c^2`$ and $`\bar G-1=\kappa^2q\bar\gamma`$, one finds the form without a division by $`c^2`$ that the program uses,

```math
\bar R=\frac{\bar e(1+k)-\kappa^2\bar\gamma-\kappa^2\frac{\bar\gamma(\bar G+1)-c^2\bar e}{\bar D+k}}{(\bar G+\bar D)(1+k)} .
```

*Check.* Multiply both forms by $`(\bar D+k)(\bar G+\bar D)(1+k)`$. The difference is $`\bar e\,[(1+k)(\bar G-k)-\kappa^2q\bar\gamma(1+k)-\kappa^2c^2]=\bar e\,[(1+k)(1-k)-d^2]=0`$.

*Bounds for $`E_1,E_2`$.* Let $`1-g'=K\kappa^2q\,\bar n`$. From $`g'-\cos m'=K\bar G`$ and $`g'\cos m'=c-\sigma'=c(1-K\kappa^2q\bar s)`$ we get $`g'=\frac12(K\bar G+j)`$ with $`j=\sqrt{K^2\bar G^2+4c(1-K\kappa^2q\bar s)}`$. So $`2(1-g')=(1+c-j)-K\kappa^2q\bar\gamma`$. With $`K^2+4c=(1+c)^2`$ one has $`(1+c)^2-j^2=-K\kappa^2q\,[K\bar\gamma(\bar G+1)-4c\bar s]`$. This gives $`\bar n=-\frac12\big[\bar\gamma+\frac{K\bar\gamma(\bar G+1)-4c\bar s}{j+1+c}\big]`$. Then $`c-\cos m'=c\,\frac{g'-1+K\kappa^2q\bar s}{g'}=cK\kappa^2qL`$ with $`L=(\bar s-\bar n)/g'`$. So $`\sin^2m'-s_n^2=(c-\cos m')(c+\cos m')`$ and $`K=s_n^2/(1+c)`$ give $`\sin^2m'=s_n^2(1+\frac{c\kappa^2qL(c+\cos m')}{1+c})=:s_n^2\varsigma^2`$. The sine is concave on $`[0,\pi]`$, so $`|\cos m_0-\cos m'|=|\int_{m_0}^{m'}\sin|\ge|\mu'|\,s_n(1+\varsigma)/2`$, and $`|\mu'|\le cK\kappa^2qL_s/s_n`$ with $`L_s=2|L|/(1+\varsigma)`$. With $`1-\cos\mu'\le\mu'^2/2`$ this gives $`E_1\le\frac{(g'+c)\kappa^2qL_s^2}{2(1+c)}`$. $`E_2\ge0`$ if $`L\ge0`$. If $`L\lt 0`$, then $`\mu'-\sin\mu'\ge-|\mu'|^3/6`$ gives $`E_2\ge-\frac{cK\kappa^4q^2L_s^3}{6(1+c)}`$. $`\square`$

By $`s_n^2=K(1+c)`$, $`\sin^2m'=K(1+c)+cK\kappa^2qL(c+\cos m')`$. Subtract $`x'^2=K+Kc\kappa(X+2\kappa qh_1)`$ or $`y^2=K+Kc\kappa Y`$. So the conditions $`\sin m'\ge x'`$ and $`\sin m'\ge y`$ are, after division by $`Kc`$, $`1-\kappa(X+2\kappa qh_1)+\kappa^2qL(c+\cos m')\ge0`$ and $`1-\kappa Y+\kappa^2qL(c+\cos m')\ge0`$.

## 7. The computation

All inequalities are proved by `verify.py` in outward rounded interval arithmetic. Each operation in double precision has relative error at most $`2^{-53}`$. The result is moved outward by $`3\cdot10^{-16}`$ times its size plus $`10^{-300}`$. Cosine and sine quotients are alternating series on $`[0,1.2]`$ with a proved tail (a larger argument marks the box as not decided). A box is a product of intervals for the variables. For each quantity the program carries an interval for the value and intervals for the partial derivatives over the box. The lower bound of a quantity is the better one of the natural bound and the mean value bound (value at the centre minus the sum of derivative bound times radius). The function $`\max(T,0)`$ has the generalised gradient. The root $`M`$ is Lipschitz and piecewise smooth, so the mean value bound is valid along segments. If the argument interval of a square root reaches zero or below, the root of the positive part is used, its derivative is enclosed by $`[0,\infty]`$ (this contains the derivative $`0`$ of the clipped part), and only the natural bound remains finite and is used.

The root $`M`$ of the clipped equation is enclosed by an interval Newton step. If the Newton image of an interval lies strictly inside the interval, the interval contains exactly one root for every parameter in the box. The program also checks $`G\gt 0`$ and $`\sin m\gt 0`$ on the enclosure. By Lemma 6 this root is then the one from geometry. A box is accepted if the enclosure is valid and either the wanted inequalities hold on the box or $`T\lt 0`$ on the box. In the second case it contains no plus contact. Boxes that are not accepted are bisected. So the final answer does not depend on how auxiliary points ($`\varpi`$, $`X_1`$, $`\vartheta`$) were chosen.

**Certificate.** The file `certificate.npz` stores the result of the search: for each group of cells the bisection tree (for each box the axis of its bisection, or the statement that it is accepted) and the auxiliary choice of each accepted box. `verify.py` rebuilds the boxes from the cells in its own text and the tree, tests the inequalities on every box that the file declares accepted, and searches nothing. The two halves of a bisected box are always both kept. A box is left out only if the program itself confirms that it lies in region C or chart P, or outside $`\kappa X\le0.8`$ in Claim 2. The certificate has to be used up exactly at the end. So a wrong certificate can only make the program fail. The inequality functions are shared by the search and the check. They are tested separately by Claim 6 and by the exact identity test below.

**Decimal constants.** Parameters such as $`0.54`$, $`0.735`$, $`0.8`$, $`0.3`$ and the cell borders mean the binary double nearest to the printed decimal. Nothing depends on the decimal value. The same double is used on both sides of each border. In Claim 2 the face is this double $`w_f`$, and the regions treat all $`w\le w_f`$. That $`0.735^2\ge0.54`$, that the skipped boxes lie in chart P ($`c+\lambda\le0.0899\le0.3^2`$), and that the cells cover the parameter square are checked for these doubles in exact fractions.

**Contact range (Claim 2).** $`T/c\lt 0`$ at $`w=0.54`$ for $`c,\kappa\in[0,1]`$, $`X\in[-1,1]`$, $`\kappa X\le0.8`$.

**The square $`(m_0,\kappa)`$** is covered by three regions. The borders are the cells listed in the function `cells`. Exact rational arithmetic checks that they cover everything.

- **Region F (Claim 3)**, moderate $`\kappa`$ (up to $`0.8`$ for $`s_n\le0.15`$, going down to $`0.56`$ for $`s_n\ge0.75`$). The hypotheses of Lemma 10 are proved for all $`X\in[-1,1]`$ and $`\sqrt w\in[0,0.735]`$. Chart A has the variables $`(s_n,\kappa)`$, $`s_n\le0.9`$. Chart B has $`(\sqrt c,\kappa)`$, $`\sqrt c\le0.7`$. They overlap since $`0.7^4+0.9^2\gt 1`$.
- **Region K (Claim 4)**, larger $`\kappa`$ up to and including $`1`$. The hypotheses of Lemma 9 are proved with $`X_1\in\{0,\frac14,\frac12,\frac34\}`$ and $`\vartheta`$ constant on each base box, for all $`w\in[0,0.54]`$. Near $`w=\frac12`$ the variable is $`v`$ with $`w=\frac12-v^2`$. Near $`c=0,\kappa=1`$ chart P is used, $`\sqrt c=\mathsf rb'`$, $`1-\kappa=\mathsf r^2(1-b'^2)`$, $`\mathsf r\le0.3`$. Boxes in region C are left out.
- **Region C (Claim 5)**, $`s_n^2+2(1-\kappa)\le\frac1{16}`$. Here $`k`$ can be arbitrarily small. Put $`s_n=\mathsf rb'`$, $`1-\kappa=\frac12\mathsf r^2(1-b'^2)`$, $`\mathsf r\in[0,\frac14]`$, $`b'\in[0,1]`$, and take $`X_1=\frac12`$, $`\vartheta=0.4\,\mathsf r`$. Let $`1-2w=\mathsf s^2a_2`$ with a scale $`\mathsf s`$. The formulas without the powers of $`\mathsf s`$ are written out below. Chart C1 has $`\mathsf s=\mathsf r`$ and $`a_2\in[-\frac12,16]`$. Charts C2 and C3 have $`a_2=1`$, $`\mathsf s=\sqrt{1-2w}\in[0,1]`$, $`\mathsf r=\rho'\mathsf s`$ and $`\rho'\in[0,\frac14]`$, with the variable $`\sqrt{2w}`$ in C3. These charts contain all $`w\in[0,\frac12+\frac14\mathsf r^2]`$. For larger $`w`$ Lemma 7 is used with the face $`a_2=-\frac12`$ (cell FC).

**The rescaled formulas of region C.** A hat marks a quantity divided by its power of $`\mathsf s`$:

```math
s_n=\mathsf s\hat s_n,\ \ \lambda=\mathsf s^2\hat\lambda,\ \ K=\mathsf s^2\hat K,\ \ 1-d=\mathsf s^2\hat\omega_0,\ \ k=\mathsf s\hat k,\ \ M=\mathsf s^2\hat M,\ \ T=\mathsf s^2\hat T,\ \ D/K=\mathsf s\hat D,\ \ \sin\vartheta=\mathsf s\hat s_1 .
```

Here $`\hat K=\hat s_n^2/(1+c)`$, $`\hat\omega_0=\hat\lambda+\kappa\hat K`$ (from $`1-d=\lambda+\kappa K`$) and $`\hat k^2=\hat\omega_0(1+d)`$.

*Contact equation.* From (6) and the equal form of $`T`$ after Lemma 5, with $`1-2w=\mathsf s^2a_2`$,

```math
\hat M(1+\mathrm{DS})=N\hat s_n^2\frac{\sin m}{s_n}-\frac{\hat s_n\hat T}{\hat D+\hat k},\qquad \hat D^2=\hat k^2+\epsilon\hat T,\qquad \hat f=(1+g)\hat M\,\mathrm{DD}-\hat KN,
```

```math
\hat T=a_2-\hat K-2w\frac{\kappa X\hat s_n^2}{1-\kappa X}+2\hat M\,\mathrm{DD}(1+gdX)-\epsilon\hat f(2\Sigma-\mathsf s^2\hat f).
```

Here $`\Sigma-Q=\mathsf s^2\hat f`$ and $`\Sigma+Q=2\Sigma-\mathsf s^2\hat f`$.

*Condition 1.* $`\eta=\frac12(1+X_1)`$ and $`\delta'=\frac{ax_1}K\sin\vartheta=\mathsf s\hat\delta`$ with $`\hat\delta^2=(1+d)(\mathsf s^2\hat\omega_0+2d\eta)\hat s_1^2`$. The numerator in $`\omega`$ has the factor $`\mathsf s^2`$, so $`\omega=\mathsf s^2\hat\omega`$ with

```math
\hat\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\hat\delta^2-(\hat\omega_0-\kappa\eta\hat K)(d(1-\eta)+1-\kappa\eta)}{(\Gamma+1-\kappa\eta)(1+c/g')g'} .
```

In $`s_n\mathcal Q`$ and in $`\frac{s_n(1+\kappa)}{k+s_n}`$ one factor $`\mathsf s`$ cancels, because $`\sin m'=\mathsf s\hat s_n\sqrt{1+c^2\omega/(1+c)}`$. So the bound of Lemma 8 is $`\mathsf s^2`$ times

```math
\hat\lambda\,(\mathcal B-\hat s_n\hat{\mathcal Q})+c\,\hat\omega(\mathcal A-\hat s_n\hat{\mathcal Q}),\qquad \mathcal B=\frac{\hat s_n(1+\kappa)}{\hat k+\hat s_n},\quad \hat{\mathcal Q}=\mathsf s\mathcal Q .
```

*Condition 2.* $`\eta=\frac12(1+Y)=\frac12(1-X)+\kappa q\Sigma`$ with $`X=X_1`$. From $`K\kappa^2cq N=1-g`$ one gets $`\Sigma=N-\mathsf s^2\hat h`$ with $`\hat h=\hat KN-g\hat M\,\mathrm{DD}`$. From $`2w=1-\mathsf s^2a_2`$ and $`\frac{\kappa(1-X)}{1-\kappa X}=1-\frac{\lambda}{1-\kappa X}`$ one gets

```math
1-\eta=\mathsf s^2\hat e,\qquad \hat e=\tfrac12(1+X)\big(\hat a+a_2-\mathsf s^2\hat aa_2\big)+\kappa q\hat h,\qquad \hat a=\frac{\hat\lambda}{1-\kappa X}.
```

The determinant is $`\delta'=\frac{ay\cos(u+\vartheta)}K=\frac a{x_1}\big(\frac DK\cos\vartheta-\frac pK\sin\vartheta\big)=\mathsf s\hat\delta`$ with $`\hat\delta=\sqrt{\frac{1+d}{1+dX}}\,(\hat D\cos\vartheta-\kappa\sqrt q\,\chi\,\hat s_1)`$. Further $`1-\kappa\eta=\mathsf s^2\hat e_1`$ with $`\hat e_1=\hat e+\hat\lambda\eta`$, and $`\Gamma=\mathsf s\hat\Gamma`$ with $`\hat\Gamma^2=(\mathsf sd\hat e)^2+\hat\delta^2`$. Now the numerator of $`\omega`$ is of order $`\mathsf s^2`$ and its denominator of order $`\mathsf s`$, so $`\omega=\mathsf s\hat\omega`$ with

```math
\hat\omega=\Big(1+\frac{1-K\kappa\eta}{g'}\Big)\frac{\hat\delta^2-\mathsf s^2(\hat\omega_0-\kappa\eta\hat K)(d\hat e+\hat e_1)}{(\hat\Gamma+\mathsf s\hat e_1)(1+c/g')g'},\qquad s_n\mathcal Q=\hat s_n\,\frac{\mathsf s^2(2\hat e_1-\hat\lambda)+\mathsf sc\hat\omega}{\hat\delta+\mathsf s\hat\Gamma\,\hat s_n\sqrt{1+c^2\omega/(1+c)}} .
```

The bound of Lemma 8 is $`\mathsf s`$ times $`\mathsf s\hat\lambda(\mathcal B-s_n\mathcal Q)+c\hat\omega(\mathcal A-s_n\mathcal Q)`$. The condition $`\sin m'\ge a`$ is $`\lambda+c\omega\ge0`$, which is $`\hat\lambda+c\hat\omega\ge0`$ in condition 1 and $`\mathsf s\hat\lambda+c\hat\omega\ge0`$ in condition 2. For $`\mathsf s\gt 0`$ these are equivalent to the hypotheses of Lemma 9. In region K the program uses the same formulas with $`\mathsf s=1`$.

**Exact identity test.** `src/identities.py` calls the formula functions of `verify.py` with elements of the prime field with $`2^{61}-1`$ elements in place of intervals and compares the results exactly with the formulas of Lemmas 5, 7 and 8, of Section 6 and of this section. Square roots are exact roots in the field, with random signs. All 114 identities hold at all random points, and six wrong variants are rejected. A false identity would survive one point only with a probability of about $`10^{-15}`$. This confirms the written algebra and its transcription. The derivations above are the proof.

**Audit (Claim 6).** At random parameters the plus contact is computed with 50 digits from the definition of $`H`$ and $`F_+=C_+`$ alone. The program compares its enclosures for $`M,T,\Sigma,D,\sin m`$, the determinants, the monotonicity terms and the normalised values of $`F_--C_-`$ with the values from the definition. This is a test of the formulas and of the code. It is not part of the proof.

## 8. Conclusion

Suppose the table is not a circle and both circles exist. Its parameters satisfy $`0\lt m_0\lt \frac\pi2`$ and $`0\lt \kappa\lt 1`$ (Section 2). By the exact covering check, $`(m_0,\kappa)`$ lies in region F, K or C. By Lemma 7 with Claim 2 (or the face in Claim 5) all plus contacts lie in the range of $`w`$ that the program treats. In region F the hypotheses of Lemma 10 hold by Claim 3. In regions K and C the hypotheses of Lemma 9 hold by Claims 4 and 5. Each lemma gives a contradiction. So $`a=b`$ and the boundary is a circle centred at $`O`$. $`\blacksquare`$

## 9. Scope

Central symmetry is used in Lemma 2(c) and everywhere after it. The question of Bialy for tables without central symmetry stays open. $`C^\infty`$ smoothness is assumed as in the question. The condition $`R\gt \max\rho`$ is used in Lemma 1. Every value of $`R`$ with this property is allowed, so there is no extra smallness condition on the field.
