# Yes: primary operators of degree N and zero modes are in bijection, with multiplicity

**Question (PC-3130).** In the Kraichnan model ($`d\ge2`$, $`0\lt \xi\lt 2`$), is there a bijection, including multiplicities, between the independent primary local operators of degree $`N`$ and the homogeneous zero modes of the inertial $`N`$-particle operator, with $`d_a=-\Delta_a`$? It was stated as "a natural conjecture" by Falkovich, Gawedzki and Vergassola (Rev. Mod. Phys. 73, 913, 2001, Section III.3.1 iv).

**Answer.** Yes, for all $`N\ge2`$, $`d\ge2`$, $`0\lt \xi\lt 2`$, in every permutation and rotation sector. No assumption on real or simple exponents or on resonances is needed. The operators are limits of renormalised products of derivatives of $`\theta`$ in the theory with diffusivity and a viscous velocity cutoff. They are classified modulo total derivatives, through their averages in homogeneous states, and descendants are time derivatives of operators.

The bijection is not built into these definitions. An operator is defined only as a convergent limit of averages of local polynomials in the smooth theory. Neither zero modes nor the inertial operator $`M_N`$ enter. That these limits are exactly the dual of the homogeneous solutions is a theorem (claim 3), and so is the action of $`\partial_t`$ as the transpose of $`M_N`$.

## Claims (all proved in `proof.md`)

1. **Ideal problem.** The generalised homogeneous solutions $`F`$ that are regular at coincidences have finite multiplicities. Regular means locally bounded, which is the same as finite local energy. The operator $`M_N`$ maps $`F`$ onto $`F`$.
2. **Crossover.** Ancient solutions of the smooth theory with growth below $`R^s`$ have the same dimension as the part of $`F`$ of degree below $`s`$, and converge to it when the dissipation scale tends to zero.
3. **Local operators.** The space $`\mathcal O_N`$ of all limits of local polynomials of degree $`N`$ (modulo total derivatives, coefficients bounded by a power of $`1/\varepsilon`$) is exactly the graded dual of $`F`$. The time derivative acts as the transpose of $`M_N`$.
4. **Correspondence.** Primaries, that is $`\mathcal O_N`$ modulo descendants, are the dual of the zero modes. So they match one to one in each sector, with $`d_a=\zeta_a-N(2-\xi)/2=-\Delta_a`$ and equal algebraic and geometric multiplicities. Each primary heads a full free tower with steps $`2-\xi`$.
5. **Forcing.** With smooth white-in-time forcing the same holds modulo operators of degree at most $`N-2`$. Stationary states are included, along subsequences of $`\varepsilon\to0`$, if their moments are locally bounded uniformly in $`\varepsilon`$. This bound is a hypothesis.

## Idea of the proof

Local solutions of the smooth equation at dissipation scale $`\varepsilon`$ form a closed subspace of $`L^2`$ of a unit cylinder. Projection on it followed by a zoom by the factor 2 is a compact operator. As $`\varepsilon\to0`$ it converges in operator norm to the ideal one, whose eigenvalues are $`2^{-\zeta}`$. A perturbed-dichotomy argument then gives claim 2. The coefficients of the smooth theory are analytic, so derivatives at one point separate its solutions. This produces the local operators. The rest is duality.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, sympy, about 75 s on one core). Output in `check_output.txt`. The program tests consequences of the theorems. It does not replace the proof. The tests are:

- the form bounds on 3750 random configurations, and the towers for $`N=2`$ (exact)
- growth of smooth regular solutions against zero-mode degrees, for $`N=2`$ (18 cases, error below $`2\cdot10^{-6}`$) and for $`N=3`$, $`d=2`$, $`\xi=0.5,1,1.5`$ (six modes, error below $`2\cdot10^{-3}`$, both sides in the same angular truncation)
- the same for $`N=3`$ in $`d=3`$ and for $`N=4`$ in $`d=2`$, both at $`\xi=1`$ (five modes each, error below $`2\cdot10^{-3}`$, in a truncated angular basis)
- explicit local operators for $`N=3`$, whose averages converge to the zero-mode coefficients (error below $`10^{-2}`$ at $`\varepsilon=10^{-5}`$, and smaller by a factor of more than 20 than at $`\varepsilon=10^{-2}`$)
- dimensions read off the operators themselves. For $`N=3`$, $`d=2`$, $`\xi=0.5,1,1.5`$ the growth of the mixing constants of four primaries in $`1/\varepsilon`$ gives $`d_a`$, which is compared with $`-\Delta_a`$ from the zero modes (error below $`2\cdot10^{-3}`$). The jets must separate the solutions (each normalised minor above $`0.05`$)
- the first descendant for $`N=2`$: in a decaying state the dissipation operator tends to $`\frac{d}{dt}\langle\theta^2\rangle`$ (relative error below 2 percent at $`\varepsilon=10^{-4}`$, for $`d=2`$, $`\xi=1`$ and $`d=3`$, $`\xi=1.3`$)
- the exact duality of descendants and zero modes at the end point $`\xi=0`$ (six cases)
- a second-rank operator in a forced stationary state for $`N=2`$ (relative error below 3 percent at $`\varepsilon=10^{-5}`$)
- negative controls (wrong $`\xi`$, and a bare monomial without mixing), which are rejected.

The $`N=3`$ and $`N=4`$ degrees printed by the program belong to a truncated angular basis. They are not converged values of the true exponents for $`N=3`$ with $`\xi\ge1`$ or for $`N=4`$. Nothing is tested for $`N\ge5`$. `src/n3.py J` prints them for other truncations. `src/check_special_functions.py verify.py` compares the covariance routine with 50-digit values.

## What was known and what is new

- Closest earlier result: D. Titov, public issue 796 on PC-3129, gives the small-distance expansion of ideal correlation functions for all $`\xi`$, also with spectator points. It says: "We do not classify all renormalized local products". Our claim 1 overlaps with it and has an independent short proof.
- Bernard, Gawedzki and Kupiainen (cond-mat/9706035) found the towers of slow modes, under assumptions on analytic continuation and absence of resonances. They call the zero modes primary objects, without constructing local operators.
- Perturbative identifications: nlin/0205052 (leading exponents, to third order in $`\xi`$) and nlin/0603031 (all orders).
- Gat, L'vov, Podivilov and Procaccia (chao-dyn/9610016) raised the possibility that diffusion is a singular perturbation of some zero modes. Claim 2 shows that no regular zero mode is lost.
- Liouville-type theorems also count solutions of polynomial growth by a limit problem. Avellaneda and Lin treated periodic coefficients, and F.-H. Lin treated asymptotically conic operators (both as reported by Li and Wang, math/0009254). Lin and Zhang (arXiv 1712.04091) treated ancient solutions of the heat equation. They do not apply as stated. They assume uniform ellipticity, or volume doubling with a mean value inequality for the heat equation. Here the coefficients degenerate at coincidences and grow like $`|x|^\xi`$. Claim 2 also needs equal dimensions with multiplicity and convergence of the solution spaces.
- B. Rubtsov (Zenodo record 25865287, 1 January 2027) proves that the scaling exponents of the scalar increments exist in the ideal model on a torus, and gives them to first order in $`\xi`$. According to its public summary (the paper itself was not read), it treats moments of increments and not local operators or their correspondence with zero modes.
- New: claims 2, 3, 4 and 5.

## What stays open

The operators are classified modulo total derivatives, in homogeneous states. The velocity has no infrared cutoff and is defined through its increments. A finite integral scale $`L`$ changes the increment covariance by a relative size $`(r/L)^{2-\xi}`$ at distance $`r`$, and this is not treated. Not addressed: whether exponents are always real, whether logarithms occur at resonances, rates of convergence, convergence of the infinite expansion, and expansions with other fields at a finite distance at the same time.
