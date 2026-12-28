# Continuum limit of the printed Tambara-Yamagami Z_5 chain

Throughout, $`\omega=e^{2\pi i/5}`$, $`\gamma=3+\sqrt5`$, $`N=L/2`$, and $`f=(f_0,\dots,f_4)=(0,0,\gamma,1,1)`$ lists the coefficients of $`P_0,\dots,P_4`$ in the printed operator $`H=\sum_i[P_{3,i}+P_{4,i}+\gamma P_{2,i}]`$. Put $`c_m=\frac15\sum_j f_j\omega^{-jm}`$, so $`f_p=\sum_m c_m\omega^{pm}`$.

**What is proved and what is numerical.** Sections 1 to 3 are proofs, valid for every $`N\ge3`$. Section 4 is a deduction from a stated assumption (A). Sections 5 to 8 give the numerical evidence for (A) and against the parafermion theory. The identification of the continuum limit is therefore numerical evidence, not a theorem.

## 1. Clock form (known, rederived)

On a periodic fusion path every second label is $`\rho`$. There are two components (the group labels sit on odd or on even places). They are exchanged by the translation by one place, so they have equal spectra. In one component the free labels are $`s_0,\dots,s_{N-1}\in\mathbb Z_5`$.

* Bond with outer labels $`a,b\in\mathbb Z_5`$ and middle label $`\rho`$. The pair $`\rho\otimes\rho`$ is in channel $`\alpha_j`$ exactly when $`a+j=b`$ (up to the orientation convention). So $`P_j`$ is the indicator of $`j`$ equal to the label difference.
* Bond with outer labels $`\rho,\rho`$ and middle label $`s`$. The associator $`[F^{\rho\rho\rho}_\rho]_{sj}=\frac1{\sqrt5}\chi(s,j)^{-1}`$ gives $`P_j=|v_j\rangle\langle v_j|`$ with $`v_j(s)=\omega^{-sj}/\sqrt5`$, again up to the sign convention of $`s`$.

The sign conventions are immaterial for spectra. Replacing $`s`$ by $`-s`$ on all sites reverses both conventions together. Complex conjugation in the $`s`$ basis reverses the second one alone, and it leaves the eigenvalues unchanged because $`H`$ is Hermitian.

Let $`|p\rangle=5^{-1/2}\sum_s\omega^{ps}|s\rangle`$, and let $`S`$ be the shift $`S|s\rangle=|s+1\rangle`$, so $`S|p\rangle=\omega^{-p}|p\rangle`$. Multiplication by $`\omega^{ms}`$ sends $`|p\rangle`$ to $`|p+m\rangle`$. Then one component of $`H`$ is the case $`D=0`$ of

```math
H_D=\sum_{i=0}^{N-1}\sum_{m}c_mS_i^{-m}+\sum_{i=0}^{N-1}f_{r_i},\qquad r_i=s_i-s_{i+1}\ (i\lt N-1),\quad r_{N-1}=s_{N-1}-s_0+D .\tag{1}
```

In the $`p`$ basis the first sum is $`\sum_if_{p_i}`$. The bond term moves $`m`$ units of $`p`$ from site $`i+1`$ to site $`i`$ with amplitude $`c_m`$, times $`\omega^{Dm}`$ on the last bond. The charge $`Q=\sum_ip_i\bmod5`$ is conserved, and $`\prod_iS_i=\omega^{-Q}`$. The number $`D\in\mathbb Z_5`$ is the twist. The question concerns $`D=0`$. The other twists are used as probes.

## 2. Momentum

Let $`T`$ move the state of site $`i`$ to site $`i+1`$ and put $`T_D=\omega^{-Dp_0}T`$. Conjugation by $`T`$ moves the twisted bond from $`(N-1,0)`$ to $`(0,1)`$. Conjugation by $`\omega^{-Dp_0}`$ multiplies the term that adds $`m`$ to $`p_0`$ on bond $`(0,1)`$ by $`\omega^{-Dm}`$, which removes the twist there. It multiplies the term that subtracts $`m`$ from $`p_0`$ on bond $`(N-1,0)`$ by $`\omega^{Dm}`$, which puts the twist there. Hence $`T_DH_DT_D^{-1}=H_D`$. In $`T_D^N`$ every digit passes site $`0`$ once, so $`T_D^N=\omega^{-DQ}`$. Writing the eigenvalues of $`T_D`$ as $`e^{-iP}`$,

```math
P=\frac{2\pi}N\Big(n+\frac{QD}5\Big),\qquad n\in\mathbb Z_N .\tag{2}
```

## 3. Exact duality between sectors

**Proposition 1.** For every $`N\ge3`$, every real list $`f`$ and all $`Q,D`$, the operator $`H`$ in sector (charge $`Q`$, twist $`D`$) is unitarily equivalent to $`H`$ in sector (charge $`D`$, twist $`Q`$), and the equivalence carries $`T_D`$ to $`T_Q`$. The momentum $`P`$ is therefore preserved.

*Proof.* Fix $`D`$ and $`Q`$. A configuration $`s`$ is determined by $`s_0`$ and by $`r=(r_0,\dots,r_{N-1})`$ of (1), and $`\sum_ir_i=D`$. For $`r`$ with this sum let $`s^{(r)}`$ be the configuration with $`s_0=0`$, and define

```math
|r\rangle=5^{-1/2}\sum_{e\in\mathbb Z_5}\omega^{Qe}|s^{(r)}+e\rangle .
```

These $`5^{N-1}`$ vectors are orthonormal. The global shift multiplies each by $`\omega^{-Q}`$, so they are a basis of the charge $`Q`$ sector. The bond term of $`H_D`$ is $`\sum_if_{r_i}`$ on $`|r\rangle`$.
Now apply $`S_i^{-m}`$. It lowers $`s_i`$ by $`m`$, so $`r_i\to r_i-m`$ and $`r_{i-1}\to r_{i-1}+m`$ (indices mod $`N`$). For $`i\ne0`$ the value $`s_0=0`$ is kept and no phase appears. For $`i=0`$ the new configuration is $`s^{(r')}-m`$, and $`5^{-1/2}\sum_e\omega^{Qe}|s^{(r')}-m+e\rangle=\omega^{Qm}|r'\rangle`$. So in the basis $`|r\rangle`$

```math
H_D=\sum_if_{r_i}+\sum_i\sum_mc_m\,\omega^{Qm\delta_{i,0}}\,|\dots,r_{i-1}+m,r_i-m,\dots\rangle\langle r| .
```

This is $`H`$ in the $`p`$ basis with $`p`$ replaced by $`r`$, with charge $`\sum r_i=D`$, and with factor $`\omega^{Qm}`$ on the bond $`(N-1,0)`$. That is charge $`D`$ and twist $`Q`$.
For the translation, $`\omega^{-Dp_0}=S_0^D`$. So $`T_D`$ sends $`s`$ to $`s'=(s_{N-1}+D,s_0,\dots,s_{N-2})`$. Then $`r'_0=s_{N-1}+D-s_0=r_{N-1}`$, $`r'_i=r_{i-1}`$ for $`1\le i\le N-2`$, and $`r'_{N-1}=s_{N-2}-(s_{N-1}+D)+D=r_{N-2}`$. For $`s=s^{(r)}`$ we have $`s'_0=r_{N-1}=r'_0`$, so $`T_D|r\rangle=\omega^{-Qr'_0}|r'\rangle`$. This is $`T_Q`$ in the variables $`r`$. $`\square`$

## 4. What a c = 1 theory must look like

**Assumption (A).** The low-energy states of the ring in all sectors are those of one compact boson. They are labelled by integers $`(q,d)`$ with $`q\equiv Q`$, $`d\equiv D`$ mod 5 and by right and left oscillator levels $`a,b\ge0`$ with multiplicity $`\pi(a)\pi(b)`$, where $`\pi`$ counts partitions. The momentum is $`P=\frac{2\pi}N(\frac{qd}5+a-b)`$, the form that (2) requires.

The leading energy is a quadratic polynomial in $`(q,d)`$. Two further points are part of assumption (A). They do not follow from Proposition 1 alone. First, duality acts on the labels as $`q\leftrightarrow d`$, so the minimum of the quadratic form lies on the line $`q=d`$. (Proposition 1 only pairs the residues mod 5. A minimum off this line would need a second, mirrored one.) Then the polynomial has the form $`A(q+d-2q_0)^2+B(q-d)^2+C`$. Second, the momentum form $`qd/5=[(q+d)^2-(q-d)^2]/20`$ is read as right weight minus left weight, with $`(q+d)^2/20`$ the weight of the right-moving current and $`(q-d)^2/20`$ that of the left-moving one. Then $`A`$ and $`B`$ are fixed by the two velocities. Sections 5 and 6 test both points. This gives

```math
E=e_\infty N+\frac{2\pi}N\Big[v_R\Big(\frac{(q+d-2q_0)^2}{20}+a-\frac1{24}\Big)+v_L\Big(\frac{(q-d)^2}{20}+b-\frac1{24}\Big)\Big]+O(N^{-2}),\qquad q_0=\rho N .\tag{3}
```

Consequences.

1. **The radius is not a free parameter.** Within (A), self-duality fixes the scaling dimensions of the vertex operators to $`x=(q^2+d^2)/10`$ (lowest value $`1/10`$). Only $`v_R`$, $`v_L`$ and $`\rho`$ depend on the couplings.
2. **The offset sits in the right-moving sector only.** The left current is odd under $`q\leftrightarrow d`$, so it cannot appear in $`H`$. The right current is even, it is not forbidden by any symmetry once charge conjugation is broken, and it has dimension 1. Its effect is the shift $`q_0=\rho N`$ and a change of velocity.
3. **Stability.** A local perturbation with the symmetry of $`H`$ has $`q,d\in5\mathbb Z`$. The lowest dimension of such a vertex operator is $`25/10=5/2\gt 2`$. It is irrelevant, and at generic $`\rho`$ it also oscillates. So the $`c=1`$ phase is stable as long as both velocities stay positive.
4. **No single limit along $`L\in10\mathbb N`$.** For $`D=0`$ the scaled spectrum depends on $`\theta_N=\rho N`$ mod 5, because $`(q,d,q_0)\to(q+5,d+5,q_0+5)`$ is a symmetry of (3). From $`N`$ to $`N+5`$ the offset moves by $`5\rho`$, which is close to 1 here. The lowest state changes its charge and its momentum with $`N`$. Every subsequence with convergent $`\theta_N`$ has a $`c=1`$ limit. This does not need an irrational $`\rho`$. For $`\rho`$ exactly $`1/5`$ the offset $`\theta_N`$ would still run through five values with period 5 in $`N/5`$. The fits give $`\rho`$ between 0.1979 and 0.1982, so $`\rho`$ is not $`1/5`$ and the offset is apparently incommensurate. Numerics cannot decide whether $`\rho`$ is irrational.

The leading corrections are the allowed operators of dimension 3. With $`j=q+d-2q_0`$ and $`h_L=(q-d)^2/20+b`$ they are the cube of the right current, which contributes $`g(j^3/20+3ja)`$ for $`a\le1`$, and the product of the right current with the left stress tensor, which contributes $`Kj(h_L-1/24)`$, both times $`2\pi/N^2`$. A term linear in $`j`$ at this order is a constant shift of $`q_0`$. At order $`N^{-3}`$ the fit uses the even polynomials $`j^4,j^2h_L,h_L^2,j^2,h_L,1`$. The cubic current term splits degenerate right levels with $`a\ge2`$. This splitting is not included, and such states lie above the windows used for the fits.

Items 1 and 3 are known for chains with parity. Berenstein and coauthors (arXiv:2311.00057) argue that self-dual $`\mathbb Z_N`$ clock chains with $`N\gt 4`$ have $`c=1`$ and radius $`\sqrt{2N}`$, that the neutral vertex operators have weights $`(N/4,N/4)`$, and that the currents are excluded because they are odd under parity. The printed chain has no such parity. Item 2 and its consequence 4 are what changes.

## 5. Evidence I: level by level match at N = 7 to 11

Exact diagonalisation gives the lowest 8 levels in every block (charge, twist, momentum), $`25N`$ blocks for each $`N`$. The parameters of Section 4 were fitted to 55 levels of the rings $`N=6,\dots,10`$ with $`N(E-E_{\min})\lt 2.5`$. They were then frozen (list `FROZEN` in `verify.py`, script `src/fit_small.py`). With them, every level with $`N(E-E_{\min})\lt 5`$ was compared with the list (3), block by block, in order and with multiplicity. No level is missing and none is left over. The table has the counts.

| $`N`$ | levels | rms deviation | largest deviation |
|---:|---:|---:|---:|
| 7 | 61 | 0.125 | 0.363 |
| 8 | 57 | 0.101 | 0.390 |
| 9 | 56 | 0.088 | 0.373 |
| 10 | 50 | 0.025 | 0.097 |
| 11 | 53 | 0.026 | 0.076 |

The ring $`N=11`$ was not used in the fit, so its row is a test of a prediction.

These windows contain 36 to 42 primaries and 14 to 19 left-moving descendants with $`b=1`$ for $`N\le10`$. Right-moving descendants start near 6.3. At $`N=10`$ and 11 the window can be widened to 6.5. It then also contains states with $`b=2`$, which test the multiplicity $`\pi(2)=2`$, and the first right-moving descendants, and the match stays complete (92 levels at $`N=10`$ and 98 at $`N=11`$, largest deviation below 0.46). Section 6 uses more descendants of both kinds. This matters for the operator content. A state with $`a=1`$ or $`b=1`$ directly above a primary is a current descendant. The parafermion vacuum has none, and a $`\mathbb Z_2`$ orbifold of the boson has no current either. So the theory is the circle boson. This statement rests on our own data and, for the clock chain with parity, on arXiv:1407.3790. That paper finds for $`N=5`$ and either sign of the coupling the two lowest dimensions $`h=1/20`$ and $`1/5`$ of a boson on a circle of radius $`\sqrt{10}`$. It does not rest on arXiv:1710.09620. There (Sec. IV.2) the limit of the antiferromagnetic $`so(5)_2`$ anyon chain is given as the rational theory $`\mathcal WD_5(9,10)`$ with $`c=1`$, equivalent to a $`\mathbb Z_2`$ orbifold of the boson. That chain has a different set of sectors, and we use that paper only for the velocities and for the ferromagnetic limit.

## 6. Evidence II: central charge

The combination $`-\frac{\pi c}{12N}(v_R+v_L)`$ in (3) is the only place where $`c`$ enters. The first estimate assumes the self-dual radius. The velocities then follow from the charge energies. The fits use the levels of $`N\le10`$ in a window and the sector minima of the larger rings from Section 7. Six choices of window, with terms up to order $`N^{-3}`$, give $`c`$ between 0.997 and 1.004. Four fits with 8 parameters and no terms of order $`N^{-3}`$ give $`c`$ between 0.985 and 0.992 (0.986 for the 35 minima with $`N\ge15`$, 0.992 for $`N\ge20`$, and 0.990 and 0.986 when the minima of $`N=10,11`$ or $`N=8`$ to 11 are added to $`N\ge15`$). So all ten fits lie in $`[0.98,1.01]`$, with $`\rho`$ between 0.1979 and 0.1982, $`v_R`$ between 0.99 and 1.00 and $`v_L`$ between 0.46 and 0.471. These intervals record the spread of the fits. They are not rigorous error bounds. With $`c=8/7`$ imposed and all 13 other parameters free, the rms residual grows by a factor of about 7 for the first window. For the widest window (3.5) it grows by about 1.6, because there the fit error at small $`N`$ dominates. In the four 8-parameter fits it grows by factors between 2 and 6.

The radius can be tested without any fit. In (3) the second difference $`E(q+1,d+1)+E(q-1,d-1)-2E(q,d)`$ divided by the distance from $`(q,d)`$ to its descendant $`a=1`$ is $`8/20=0.4`$, whatever $`v_R`$ and $`\rho`$ are. The same holds for $`E(q+1,d-1)+E(q-1,d+1)-2E(q,d)`$ and $`b=1`$.

| $`N`$ | right, around (2,2) | left, around (2,2) | right, around (2,1) | left, around (2,1) |
|---:|---:|---:|---:|---:|
| 7 | 0.407 | 0.375 | 0.416 | 0.382 |
| 8 | 0.408 | 0.381 | 0.413 | 0.386 |
| 9 | 0.407 | 0.385 | 0.410 | 0.389 |
| 10 | 0.406 | 0.388 | 0.408 | 0.392 |
| 11 | 0.405 | 0.390 | 0.407 | 0.393 |

All twenty values are within 0.026 of 0.4 and those at $`N=11`$ within 0.011.

A second estimate does not assume the radius. The windows above contain no right-moving and few left-moving descendants, so the velocities are measured separately. For every isolated level-one descendant up to scaled energy 8.5 the distance to its own primary is taken, and the leading term in $`1/N`$ is extracted with the correction terms $`j/N`$, $`1/N^2`$, $`j^2/N^2`$ and $`(q-d)^2/N^2`$. Five selections (36 to 47 right-moving and 38 to 74 left-moving spacings) give $`v_R`$ in $`[0.96,1.02]`$ and $`v_L`$ in $`[0.44,0.49]`$. This agrees with the values from the charge energies, so it confirms the self-dual radius to about 2 percent. The product $`c(v_R+v_L)`$ comes from fits in which both charge energies carry a free factor. The quotient gives $`c`$ in $`[0.95,1.05]`$ (the 15 combinations lie between 0.99 and 1.02). The value $`8/7`$ would need $`v_R+v_L=1.28`$ instead of the measured 1.43 to 1.47.

A third estimate uses the entropy $`S`$ of half the ring, $`S=\frac c3\ln N+\text{const}`$. The constant depends on the densities $`q/N`$ and $`d/N`$, so sizes may only be compared at fixed densities. The states with $`q=d=N/5`$ are the minimum over all sectors for $`N=5m`$. Their entropies give a slope $`c`$ between 0.96 and 1.06.

## 7. Evidence III: predictions for larger rings

The frozen parameters contain no information from rings with $`N\gt 10`$. The lowest energy of a sector is predicted as the minimum of (3) with corrections over $`(q,d)`$ in the residue class. A density matrix renormalisation group code with conserved charge on the closed ring (`src/dmrg_ring.py`) gives variational energies for $`N=15,20,25,30,35,40`$, with up to 450 states and largest discarded weight below $`6\times10^{-7}`$ in the last sweep. All agree with the prediction within 0.04 in $`N E`$, including the absolute energy. For comparison, the gaps between the sectors are of order one in the same unit.

The small residuals at $`N=40`$ are systematic. All five $`D=0`$ sectors lie about 0.024 below the frozen prediction in $`NE`$, with a spread of 0.0006. A common residual that grows like $`N^2`$ is a shift of $`e_\infty`$, here by $`-1.5\times10^{-5}`$, and the joint fits of Section 6 absorb it. At fixed $`e_\infty`$ it could be misread as a shift of $`c`$ by about $`+0.06`$. The same shift of $`e_\infty`$ also accounts for the mean residuals at $`N=20`$ and 30 ($`-1.3\times10^{-5}`$ per site). At $`N=15`$ the mean residual is 0.0025 in $`NE`$ with the opposite sign, so there other small errors dominate.

The energies are read from files. Six of the states are stored in `states/`: the ground states of the five sectors $`D=0`$ at $`N=40`$ and of $`Q=4`$, $`D=0`$ at $`N=20`$, with at most 300 bond states. `verify.py` contracts them, so their energies and momenta do not rest on our production code. The stored energies are upper bounds for the sector minima up to rounding in double precision, and they lie within 0.01 in $`NE`$ of the table. The other large-ring values can only be checked by running `src/dmrg_ring.py`. On this machine one $`N=40`$ run up to 300 bond states (the stored ones) took about 6 minutes and one up to 450 bond states about 12 minutes, on one core each with several runs in parallel. A run at $`N=20`$ took about 2 minutes.

The predicted label also fixes the lattice momentum $`qd/5`$. For $`D=0`$ the predicted twist label moves from $`d=0`$ at $`N=10`$ to $`d=5`$ at $`N=15`$ to $`30`$ and to $`d=10`$ at $`N=40`$. For example, the ground state of the $`D=0`$ ring at $`N=20`$ has $`(q,d)=(4,5)`$ and momentum $`4\cdot2\pi/20`$. The measured expectation value of $`T_D`$ has modulus above 0.995 and the predicted phase in every sector where it was computed. In the parafermion theory the sector minima at $`D=0`$ are spinless. A shift of the labels can add to them only multiples of $`2\pi/5`$, which are multiples of 4 in units of $`2\pi/20`$. The measured values at $`N=20`$ are $`5,6,2,3,4`$ for $`Q=0,\dots,4`$, which is not of this form for any common offset. One start at $`N=15`$, $`Q=4`$ ended in a higher level with momentum 0. This is the state $`(4,0)`$ instead of $`(4,5)`$. Its energy 6.87589 agrees with the predicted 6.87583. The two levels lie 0.008 apart, which explains the scatter near 0.008 that issue #8787 reports for this sector.

## 8. Why this excludes the parafermion theory

1. **Sector gaps on the closed path.** For $`D=0`$ the $`\mathbb Z_5`$ parafermion theory gives sector minima at $`x=0,\frac4{35},\frac4{35},\frac6{35},\frac6{35}`$ up to a relabelling of the charge. Let the mismatch be the relative norm of what remains of the four sorted gaps after the best velocity is fitted. It is at least 0.28 at $`N=10,15,20,30,40`$. It is also at least 0.28 on a grid of 500 offsets and nine ratios $`v_L/v_R`$ from 0.1 to 1 in the limit (3). So within (3), on this grid, no value of the offset imitates the parafermion values. For the ferromagnetic control at $`N=8`$ it is below 0.05.
2. **Central charge.** Section 6.
3. **Descendants.** The primaries have partners one unit of momentum away with the spacing of a current descendant (Sections 5 and 6). In the parafermion theory the vacuum has no state at level one.
4. **Path to a solved point.** In centred labels $`f'_j=f_{j+2}`$ the printed list is $`(\gamma,1,1,0,0)`$. The list $`(\gamma,1,t,0,1-t)`$ joins it to $`(\gamma,1,0,0,1)`$ at $`t=0`$. That is the antiferromagnetic Fateev-Zamolodchikov chain, a known $`c=1`$ point. At $`N=8`$ the tower fit works at $`t=0,0.1,\dots,0.9`$ with no missing or additional level (`runs/path_fit.txt`). The offset density moves from $`2.500`$ to $`3.138`$, and to $`0.198+3`$ at $`t=1`$ in these labels. Both velocities stay above 0.49. At $`t=0`$ the fit gives $`v_R=v_L=0.863`$. The exact value is $`\frac54d_1\sin\frac\pi5=0.860`$ with $`d_1=(\gamma+2\cos\frac{2\pi}5)/5`$, from the velocity $`5/4`$ in arXiv:1710.09620. So the printed chain lies in the same $`c=1`$ phase as this point.

A heuristic remark on the other side. Cardy (hep-th/9210002) shows that on the self-dual line the parafermion theory has a duality-even chiral perturbation with weights $`(\frac{N_c+4}{N_c+2},\frac2{N_c+2})`$ for $`N_c`$ states. For $`N_c=5`$ this is $`(\frac97,\frac27)`$, of dimension $`\frac{11}7\lt 2`$. So the parafermion point is unstable to breaking charge conjugation. We do not use this in the argument.

## 9. The operator behind Fig. 21

Let $`H'=-\sum_i(P_{1,i}+\gamma P_{2,i}+P_{3,i})`$. For $`5\mid N`$ a common shift of all labels by 2 is unitary in the sector $`D=0`$. (Conjugate by $`\prod_iZ_i^{-2}X_i^{2i}`$, as in issue #8787.) It turns $`H'`$ into the chain with $`f=-(\gamma,1,0,0,1)`$. Its nonconstant Fourier coefficients are $`-d_1`$ and $`-d_2`$ with $`d_k=(\gamma+2\cos\frac{2\pi k}5)/5`$. We have $`d_1/d_2=\sin\frac{2\pi}5/\sin\frac\pi5`$. So $`H'`$ is, up to a constant, $`d_1\sin\frac\pi5`$ times the ferromagnetic Fateev-Zamolodchikov chain. Its continuum limit is the $`\mathbb Z_5`$ parafermion theory with $`c=8/7`$ (arXiv:1710.09620, Sec. IV.2), and the fusion path has two copies. The algebra for the opposite sign is in issue #8787.

Two facts are added here. First, all levels with $`x\lt 1.3`$ in all $`25N`$ blocks at $`N=6,7,8`$ match the parafermion sector contents one to one, with the exact velocity $`5d_1\sin\frac\pi5=3.441`$ and no fitted number. Second, $`H'`$ reproduces our reading of the markers of Fig. 21 of arXiv:2605.28946 within 0.01 (entropy at $`L=20,40`$ and logarithm of the gap at $`L=20,30,40`$, the largest difference is the gap at $`L=40`$), while the printed operator has a logarithm of the gap that is off by more than 0.5 at $`L=20`$. So the figure is consistent with $`H'`$ and not with Eq. (127) as printed. The couplings $`P_1-(2+\sqrt5)P_2+P_3`$ have the same spectrum up to a constant, so the figure cannot tell these two apart.

This part is a supporting remark. The marker positions were digitised by us with a reading error of about 0.002, and no program can check that step. At $`L=40`$ the differences are 0.005 (entropy) and 0.009 (logarithm of the gap), which is several reading errors. The answer to the question does not use this section.

## 10. What is not proved

The continuum limit itself is not proved. Assumption (A) is supported by the data above and by the absence of relevant operators. A flow that starts only beyond $`N=40`$ cannot be excluded by numerics alone, but (A) leaves no relevant symmetric operator that could drive it.
