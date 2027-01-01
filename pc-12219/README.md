# PC-12219: rotational diamond waves with zero surface tension

**Answer: yes.** Small three-dimensional gravity waves in the stated symmetry and vorticity class exist near a uniform flow, with zero surface tension and with vorticity that is not identically zero.

The law h is found together with the wave. It depends on the amplitude eps and on the speed c of the wave, so each law belongs to one wave, and the vorticity is of size at most C exp(-1/eps) in an interior layer. This differs from arXiv 2204.13093 (positive surface tension), where h is given first and a branch of waves is found for it. The question asks for "some smooth law h with small derivative and suitable lattice periods", and this form is proved in full.

## Result

Let g > 0, d > 0, and let mu_0 satisfy mu_0 d >= tanh 2. Let K tanh(K d) = 2 mu_0, k_1^2 = K^2 - mu_0^2, c_0^2 = 2 g mu_0 / k_1^2. For every k >= 1 and every small eps > 0 there is an exact steady Euler flow u under gravity, with p = 0 on the free surface, such that

- L_x = 2 pi/k_1 and L_y = 2 pi/mu with |mu - mu_0| <= C eps, all symmetries and the diamond lattice of the question hold,
- the surface is real-analytic and equals -eps (c_0 k_1/g) cos(k_1 x) cos(mu y) + O(eps^2), so it depends on two independent directions,
- curl u = grad h(q) x grad tau, and this vorticity is not identically zero,
- h is smooth, and the derivative of order i+1 of h is at most C_i eps^(-2i) exp(-1/eps), so h' is small in every C^i norm.

The velocity is in C^(k+1,alpha) up to the boundary. No parameter set is removed: every mu_0 in the stated half-line works. A second theorem covers every rational nu_0 > 1 in place of 2, for all large mu_0 outside a countable set.

## Claims

1. Main theorem (proof.md, sections 1 to 13). The program only illustrates it: it runs the Newton iteration of the proof and checks the computed irrotational wave with an independent harmonic series.
2. The five hypotheses on the flat problem hold for nu_0 = 2 and every mu_0 with mu_0 d >= tanh 2 (proof.md, Proposition 12.1). The inequalities are checked in interval arithmetic.
3. The formulas for the derivative of the surface equations in coordinates along the surface streamlines (Lemmas 6.1 and 6.2). Proved, and tested against difference quotients.
4. The column estimate (7.1) for the linearised operator with variable coefficients. It replaces a descent method with pseudodifferential operators. Proved, and tested up to mode (24,1152).
5. The formula (11.2) for the orbital time q, which allows a vorticity law that acts only in an interior layer. Proved, and tested by integration of streamlines.

## How to reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 15 seconds on one core). The saved output is `check_output.txt`. Three negative controls are included: an irrational parameter, a formula without its residual term, and a wrong sign in the conjugation. The theorem does not rest on the floating-point tests. It rests on the written proof. The pass thresholds of claims 1, 4 and 5 were set after the quantities had been measured, so these claims are illustrations and not independent evidence. Printed minima are rounded down and printed maxima are rounded up.

## Idea of the proof

The vorticity is placed in a layer away from the bed and the surface, where the orbital time takes values that occur nowhere else. For a given vorticity in this layer, the surface equations contain it only through an analytic field. They are solved by a Newton iteration in spaces of analytic functions. The period L_y is an extra unknown that keeps an averaged coefficient of the linearised operator equal to a rational number, and then the divisors stay away from zero. The Schauder fixed point theorem then matches the vorticity with the law h.

## Closest earlier results

- Seth, Varholm, Wahlen, arXiv 2204.13093, Theorem 1.2: the same class with strictly positive surface tension. New here: surface tension zero.
- Iooss, Plotnikov, arXiv math/0601551, Theorem 1.3: zero surface tension, irrotational, infinite depth. Their introduction reports that Plotnikov treated irrotational waves in finite depth for fixed rational parameter values. The rational choice is his idea. The paper cited there is Dokl. Akad. Nauk SSSR 251, no. 3 (1980), 591-594. We did not read it. New here: nonzero vorticity.
- Groves, Nilsson, Pasquali, Wahlen, arXiv 2307.01702: for gravity waves on Beltrami flows only formal or approximate solutions, in a different vorticity class. Talk announcements by S. Pasquali (joint work with D. Nilsson and E. Wahlen) describe small doubly periodic gravity waves on Beltrami flows, not symmetric in the direction of propagation, and name small divisors for zero surface tension. We know them only from web search summaries and found no paper with a proof. There the vorticity is parallel to the relative velocity, so the class differs from the one of this problem.
- The survey arXiv 2109.09208 (at the end of its part on symmetric diamond waves with small vorticity) calls "the existence of pure gravity waves" in this class "an important open question".

## What stays open

One law h for a whole branch (here h depends on eps and h' is exponentially small), vorticity up to the surface, irrational nu_0, and waves of large amplitude.
