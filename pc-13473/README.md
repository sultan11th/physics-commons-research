# A Liouville quasi-periodic torus can be completely isolated, also for real-analytic Hamiltonians

**Answer.** (a) yes, (b) yes. For every d >= 3 and for a residual set of frequencies ω in R^d (all of them rationally independent and Liouville) there is a real entire Hamiltonian
H = ω·I + O(|I|^2) on T^d x R^d such that every nonempty compact invariant set contains T0 = T^d x {0}. So T0 is the only invariant torus with rationally independent flow in the whole
phase space, whatever frequency or dimension is allowed. H can be taken as close to ω·I as we like on any given complex ball. For d = 2 the same holds with C^∞ Hamiltonians.

**Method.** The method is not new: it is standard approximation by conjugation (Anosov and Katok), and Theorem B is a short adaptation of Fayad and Saprykina (arXiv:1602.02659, Theorem 1).
New are the statements, the entire block that fixes T0, and the use of two independent resonances per step so that no invariant hyperplane survives.

## Claims

1. Building block. The time-1 map of C|π_k I|^2 sin(2π k·θ) is explicit, entire with entire inverse, symplectic, fixes T0 pointwise, and conserves w·I when k·w = 0. (proof.md, Lemma 1)
2. Escape. For d >= 3, two independent resonances k, k' orthogonal to w, and C large, every torus {I = I*} has an image that contains a point with I = I*, and for |I*| >= e also a point with |I| > M. (Lemma 2)
3. Theorem A. The real entire example for every d >= 3 and residually many ω. It answers (b) and hence (a). (Sections 2 to 5)
4. Theorem B. The C^∞ example for d = 2. (Lemma 3 and Sections 2 to 5)
5. Corollary C. No equilibrium and no periodic orbit exists. Every half-orbit that is bounded in I accumulates on all of T0. Every orbit with H ≠ 0, so almost every orbit, is unbounded in both time directions.

Claims 1 to 5 are proved in `proof.md`. The program checks claims 1 and 2 on exact rational samples. For claims 3 to 5 it checks finite stages only, because a program cannot check the limit.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 10 to 15 seconds). The output is in `check_output.txt`. Every claim has a negative control.
In claim 2 the exact test replaces 2π by a rational number just below it. This is valid, because the escape bound increases with this factor and the return point does not depend on it (proof.md, Section 7).

## What stays open

- The real-analytic case d = 2. The method does not reach it. Section 6 of `proof.md` explains the obstacle.
- An explicit arithmetic condition on ω. The set of ω is residual but not described by a formula. In the proof ω must be close to rational vectors at distances that depend on the earlier
  steps. Farré and Fayad do give an explicit condition, their (4.6), for their weaker conclusion. We do not know whether (4.6) is enough for isolation.
- The result is an existence proof. The Hamiltonian is a limit and has no closed form, and the finite stages are not numerically tame.
  Already in the two-stage test of claim 3 (n = 2, tori with |I*| up to 2.5e6) actions above 1e24 occur.

## Closest earlier result

Farré and Fayad (arXiv:1912.01575, J. Eur. Math. Soc. 2022), Theorem G and Remark 5. Their entire examples keep the hyperplane {r_d = 0} foliated by tori of frequency ω, and they state that the
existence of completely isolated Liouville tori "is still open, even for smooth Hamiltonians". Here no other torus survives.

## Other open questions this answers

Bounemoura (arXiv:1412.0509) asks for a nonresonant ω: "Assume ω is non-resonant and H real-analytic, is T_ω accumulated by KAM tori?" (Question 1) and "Assume ω is non-resonant and H smooth, is
T_ω accumulated by KAM tori?" (Question 3). The examples here show that the answer to both is no in general: for real-analytic H in every dimension d >= 3, and for smooth H in every dimension d >= 2.
