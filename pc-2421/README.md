# Yes: every integrable surface metric is a $`C^\infty`$ limit of metrics with positive Liouville entropy

Let $`g`$ be a smooth Riemannian metric on a closed surface with completely integrable geodesic flow. Every $`C^\infty`$ neighbourhood of $`g`$ contains a smooth Riemannian metric on the same surface whose unit speed geodesic flow has positive Kolmogorov-Sinai entropy for normalized Liouville measure. The full proof is in `proof.md`.

The question is Problem 2.18 of P. Berger, *Wild dynamics on manifolds* (arXiv 2510.12929): "Show that an integrable surface geodesic flow can be perturbed to display a positive metric entropy." The theorem covers the strong reading, in which every integrable metric can be perturbed inside the class of Riemannian metrics.

## Claims

1. **Theorem 1 (the question).** The statement above, for every closed surface (orientable or not) and every integrable $`g`$. Proved in `proof.md`.
2. **Theorem 2 (stronger).** The same conclusion holds for every smooth metric on a closed surface with a closed geodesic that is not hyperbolic. No integrability is needed. Proved in `proof.md`, Sections 3 to 7.
3. **Proposition 4.** Every integrable metric can be perturbed arbitrarily little to have a non-hyperbolic closed geodesic. The hard case is a family of invariant tori with constant irrational rotation number. Proved in `proof.md`, Section 2.
4. **Lemma 3 (exact correction).** In a thin tube of geodesics a small non-conformal change of the metric can send one prescribed Lagrangian graph to another and keep a second graph over the same strip invariant, both exactly and by an explicit formula. Proved in `proof.md`, Section 1.3.
5. **Lemma 9.** Long returns along a homoclinic band converge, after rescaling the momentum by $`\lambda^N`$, to the explicit map (32), with error $`O(N\lambda^N)`$ in every $`C^k`$. Proved in `proof.md`, Section 4.

## What the program checks

Run `python3 -I verify.py` in this folder. It takes about 10 seconds and needs a Python 3 that has numpy, scipy, sympy and mpmath installed (used here: Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0, mpmath 1.4.1). It tests explicit steps of the proof. It is not a proof of the theorem. Its own numbering is the following.

- CLAIM 1: Lemma 3, by integrating the corrected geodesic flow on a flat strip. Negative control: the conformal correction destroys the second graph. It also tests the powers of $`\rho`$ in the bound (28) of Section 3.4 on the flat strip, with 120 digits.
- CLAIM 2: Lemmas 9 and 10, on a model saddle with 60 digits. Negative control: a wrong sign.
- CLAIM 3: the trace formulas and the algebra of Lemmas 2 and 11 and of (21), exact. Negative control: a repeated direction.
- CLAIM 4: the join of Sections 1.4 and 3.4 on a kicked twist map, in floating point.
- CLAIM 5: the periodic points of Section 2.3 on a model map, with 50 digits.

The output is in `check_output.txt`.

## What the proof quotes

Two results of Berger and Turaev on maps of the plane (arXiv 1704.02473, Propositions 2.1 and 2.2, with the corrigendum in version 2), and textbook facts (Sard, Liouville-Arnold, Birkhoff normal form, invariant manifolds, Pesin's formula). A remark in Section 6.1 explains why Proposition 2.2 is needed and cannot simply be replaced by Lemma 3 with our estimates.

The powers of the small parameter in Section 3 are collected in a table at the end of Section 3.4. The count of derivatives in the last step is a table in Section 6.3.

## Closest earlier results and what is new

- arXiv 2612.10547 (F. Liu, X. Liu, R. Ures, Y. Zhang), Theorem 1.1, and arXiv 2612.33427 (A. Clarke): the round two-sphere only. They realize every nearby return map of a closed geodesic by a conformal metric with a Nash-Moser argument. The first paper announces a treatment of the more general case. We found no such paper on 1 January 2027.
- arXiv 2009.11651 (Burago, Chen, Ivanov): all integrable systems, but with Finsler or Hamiltonian perturbations. Remark 2 there says that for Riemannian metrics "this remains an open problem".
- arXiv 2612.45986: density of positive metric entropy for convex billiards. Our Sections 3 to 6 follow the same general strategy (exact connection, long return, one place reserved for the final correction), and Lemma 8 and the product argument in Lemma 9 are taken from there. Both are proved in full in `proof.md`, so nothing here depends on that preprint.

New here: the theorem for every integrable metric, Theorem 2, the reduction in Section 2, and Lemma 3. Lemma 3 replaces Nash-Moser arguments and fixed point equations in the last step.

## What stays open

Nothing in the stated question. The proof gives no lower bound for the entropy in terms of the size of the perturbation. It does not give real analytic metrics. It does not say that metrics with positive entropy are generic. The final metric is in general not conformal to $`g`$.
