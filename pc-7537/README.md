# No amplification: coupled linear perturbations of all Durgut-Kunduri AdS5 solitons stay uniformly bounded

**Answer.** The linear evolution has a uniform bound in a regular, nondegenerate energy norm. Amplification by arbitrarily large factors does not occur.

**Theorem.** Take any smooth supersymmetric multicharge soliton of arXiv:2111.06831 (any number $`N`$ of vectors, any $`C_{IJK}`$ with the symmetric space condition and an AdS$`_5`$ vacuum without ghosts, any charges $`q_I\gt 0`$ with $`\alpha_0=\alpha_1`$). Consider all finite-energy perturbations of metric, gauge fields and scalars that satisfy the linearized constraints, are regular at the bolt and have fixed boundary sources. Modulo pure gauge,

```math
\|[u(T)]\|\le C\,\|[u(0)]\|\quad\text{for all }T\in\mathbb R,
```

with $`C`$ depending only on the background. The norm is a weighted $`H^1\times L^2`$ norm that is nondegenerate everywhere, also on the evanescent ergosurface. The same bound holds after the further quotient by stationary variations of the parameters. No derivatives are lost and no symmetry is assumed.

**The one hypothesis on the theory.** The kinetic matrix $`Q_{IJ}`$ must be positive definite in the vacuum, $`X^I=\bar X^I`$. It is then positive definite along every soliton (`proof.md`, Lemma 0). For $`U(1)^3`$ supergravity this is automatic. It does not follow from $`C_{IJK}\ge0`$ and $`q_I\gt 0`$ alone. `proof.md` gives a theory with these properties that has a ghost already in the vacuum.

**Idea.** The Killing field $`\partial_T`$ is timelike everywhere. It is the average of two Killing fields $`V,V'`$ built from Killing spinors. A Witten-Nester identity with vector multiplets, expanded to second order, shows that the energies of $`V`$ and $`V'`$ are nonnegative. So the energy of $`\partial_T`$ is nonnegative. It also controls the full norm up to a compact error. Its kernel is exactly two-dimensional (rotations of the soliton by broken $`SU(2)_R`$) and the symplectic form is nondegenerate on it. This excludes growing modes and linear growth.

## Claims

1. The off-shell Witten-Nester identity with vector multiplets holds for all $`C_{IJK}`$ of the theory. Exact check of all coefficients in `verify.py`. The reduction to finitely many coefficients is in `proof.md`, Lemma 10.
2. Every soliton of the family has a doublet of global Killing spinors, and $`\partial_T`$ is timelike: $`\mathcal N^2-|\beta|^2=f_0^2+4b^2\gt 0`$. Exact check.
3. The conserved energy of $`\partial_T`$ is a coercive form plus a compact form on the constrained, gauge-fixed perturbations. Proved in `proof.md`, Proposition 9. The decay rates and constants used there are checked.
4. The energy is nonnegative, its kernel has dimension two, and $`|\Omega(k_1,k_2)|=4\pi^2/\alpha_0\neq0`$ on it (units $`16\pi G=g=1`$). Proved in `proof.md`, Propositions 12 and 14. The algebra is checked exactly. The zero-mode equations are derived twice, by two different programs inside `verify.py`.
5. The uniform bound of the theorem. Proved in `proof.md`, sections 7 and 8. `verify.py` tests the energy formula behind it in two sectors with code that does not use the proof (one exact, one numerical at nonlinear level).

A PASS line covers only what the program tests. The functional analysis (claims 3, 4, 5) rests on the written proof.

## Reproduce

`cd out && python3 -I verify.py` (about one minute, needs numpy and sympy). `python3 -I verify.py 1 3` runs single parts. The saved output is `check_output.txt`. Four negative controls are included: wrong Chern-Simons sign (twice), reversed extrinsic curvature, and reversed rotation in the second derivation of the zero-mode equations.

`src/radial_energy.py` is a separate numerical test of the energy in the $`SU(2)\times U(1)`$ invariant sector. Its output for four charge sets is in `runs/`. It found no negative direction. It is supporting evidence and not part of the proof.

## Closest earlier results

- arXiv:2111.06831 (Durgut, Kunduri) constructs the solitons and suggests, from stable trapping, that they are nonlinearly unstable and likely also linearly unstable. The theorem shows that the linear instability does not occur in the sense of the question.
- arXiv:1810.03026 (Keir) proves amplification for the wave equation on geometries with evanescent ergosurfaces and asymptotically flat or Kaluza-Klein ends. It does not cover AdS ends.
- arXiv:2508.19108 is the closest positivity result: BPS inequalities by Witten's method in minimal gauged supergravity with exact $`F`$. It leaves the use of spin$`^c`$ structures open. The solitons here need them.
- hep-th/0611111 (section 4) and hep-th/0701115 are the closest in method: Witten-Nester positivity as a stability argument for a supersymmetric background (D-term strings). They give no norm, no coercivity and no kernel. arXiv:1201.0463 is the canonical energy method.

New here: the coupled statement itself, the identity for general $`C_{IJK}`$ in this form, the use on the spin$`^c`$ bundle at fixed flux, the coercivity, the exact kernel, the flux directions, and the uniform constant.

## What stays open

The nonlinear evolution, decay or its absence for particular data, and the numerical size of $`C`$.
