# Smooth exactly omnigenous equilibria with a magnetic axis and nested flux surfaces are axisymmetric, given arXiv:2612.38852, Theorem 1

**Question.** Let $`B`$ be a $`C^\infty`$ magnetohydrostatic equilibrium without zeros on a solid torus, with a magnetic axis, nested flux surfaces and a dense set of irrational surfaces. Suppose that it is exactly omnigenous (zero mean first-order radial drift for every trapped orbit). Must it be axisymmetric, or is there a non-axisymmetric example?

**Answer: yes, it must be axisymmetric, given arXiv:2612.38852, Theorem 1.** Let $`B`$ be an equilibrium of this class. No analyticity is assumed. If the mean radial drift of every trapped orbit vanishes on a dense set of irrational surfaces, then $`B`$ is quasisymmetric on every flux surface (proved here). By Theorem 1 of F. Rudolph, arXiv:2612.38852, it is then axisymmetric.

The last step uses that theorem as published. It is a preprint of December 2026. Its author gives an overview and a Lean formalization, and says that the complete proof was not personally checked by the author. We did not check it either. Everything before that step is proved in `proof.md` and does not depend on it.

## Claims

1. **Field lines are analytic in time.** In a smooth equilibrium every field line, parametrized by the flow of $`B`$, is a real-analytic curve. A short local proof is given (Theorem 1). The fact was known for the Euler equations and is stated in arXiv:2612.38852, Lemma 1.
2. **Exact inversion.** Zero mean drift for all trapped orbits is equivalent to a statement without orbits. The kernel identity is that the integral of $`(2h-b)/\sqrt{(h-b)(c-h)}`$ over $`b\lt h\lt c`$ equals $`\pi c`$ (Lemma 4.1).
3. **One surface.** On an irrational surface of a smooth equilibrium, exact omnigenity and exact quasisymmetry are equivalent (Theorem 2). No analyticity of the field and no genericity is assumed. Maxima of any order, several wells and inflection points are allowed.
4. **All surfaces.** Exact omnigenity on a dense set of irrational surfaces gives quasisymmetry on every surface (Theorem 3). Given arXiv:2612.38852, Theorem 1, an equilibrium on a solid torus with a magnetic axis is then axisymmetric. Conversely, axisymmetric equilibria are omnigenous on irrational surfaces (Theorem 4).
5. **Force balance is needed.** There is a smooth function on the torus of angles that satisfies the omnigenity condition on one irrational surface and is not quasisymmetric (Theorem 5).

## What is new, and the closest earlier result

The closest earlier result is F. Chiba, doi:10.5281/zenodo.25574479 (Theorem C.1, Corollary 2.6) and doi:10.5281/zenodo.25586361 (Theorem 12.1(b)). It proves the same implication for real-analytic equilibria. The first record was uploaded on 23 December 2026, and both have the publication date 24 December 2026. Cary and Shasharina (Phys. Plasmas 4, 3323, 1997) state in their abstract that exactly omnigenous magnetic strengths that are far from quasihelical are nonanalytic. We could read only the abstract, so we claim no priority for the idea of an expansion at the maxima of $`|B|`$. The question asks about smooth equilibria. These need not be analytic across the field lines, and the analytic proofs do not apply to them. New here is the smooth case (Theorems 2, 3 and 4). The new steps are Sard's theorem for the extrema of $`|B|`$, a semicontinuity argument for maxima of varying order, and continuation along single field lines.

The question is stated as open in M. Landreman, arXiv:2609.26742: "A related open question is the existence of non-axisymmetric equilibria satisfying exact omnigenity."

## How to reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, under one minute on one core). The output is in `check_output.txt`.

The program tests formulas. It does not prove the theorems. What a PASS means:

- Claim 1: the div-curl identities of the proof hold on an explicit three-dimensional equilibrium with residual below 1e-9. A version without the cutoff term fails.
- Claim 2: the kernel identity and the primitive of the drift weight are checked symbolically. A wrong kernel fails.
- Claim 3: the series at maxima of orders 2, 4 and 6 are checked with 60 digits. The linearised condition has only quasisymmetric solutions for three profiles and five helicities (finite sets of modes, smallest relative singular value above 1e-5). With closed field lines the same test fails, as it must.
- Claim 4: in the explicit family of arXiv:2609.26742, Section 3, the relative mean drift is below 1e-7 for the axisymmetric member and above 0.01 for a non-axisymmetric one.
- Claim 5: the example of Theorem 5 has relative mean drift below 1e-5 and a non-quasisymmetric Fourier amplitude above 0.0124.

`src/random_members.py` repeats the test of claim 4 for random members of the family (output in `runs/random_members.log`).

## What stays open

- An independent check of arXiv:2612.38852, Theorem 1.
- Equilibria with an interval of surfaces on which the transform is one constant rational number.
- Smooth equilibria on toroidal shells without a magnetic axis. The proof gives quasisymmetry on every surface there. Axisymmetry is known for real-analytic fields under conditions on the transform (Chiba).
- Quantitative versions for nearly omnigenous fields.
