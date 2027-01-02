# The multiplier spectrum is generically injective on M_d^N: d > N is new, d <= N is issue #16411

**Answer: yes.** For all N >= 2 and d >= 2 the multiplier spectrum is generically injective on M_d^N, where the case d <= N is public issue #16411 (gitchw) and the case d > N is proved here. This means: there is a nonempty Zariski open subset U of M_d^N such that for [f] in U no other conjugacy class has the same multiplier spectrum.

- d > N (new): the characteristic polynomials of the derivatives at the fixed points of f and of f^2 determine a generic f. For (N,d) = (2,3) the fixed points of f alone suffice.
- 2 <= d <= N (cited): issue #16411 shows that the fixed points of f alone suffice. In particular the cases d = 2 for all N >= 2, and d = 3 for N >= 3, are not proved here. Issue #16411 has a written proof without a checker, and the answer for d <= N depends on it. For N >= 3 and 4 <= d <= N, Proposition 11.1 gives a second proof with periods 1 and 2.

## Claims

Claims 1 to 4 are steps of the proof. They are for general maps.

1. Let d > N >= 2. The ordered list of the characteristic polynomials at the fixed points is an immersion on M_d^N near a general class. (Propositions 2.1 and 3.1. For N = 2, d = 3, 4, 5 by an exact rank certificate.)
2. Let d > N >= 2. If g is a second class with the same spectrum as a general f, then at least a 2-dimensional space of radial deformations F + Lx, deg L = d-1, of f is matched with radial deformations of g. (Propositions 3.1 and 4.2.)
3. Let d > N >= 2 and (N,d) ≠ (2,3). The pairs {p,q} with F(p), F(q) on the line pq form a smooth connected surface with ample canonical class. Equal spectra give an isomorphism of these surfaces for f and g, and this isomorphism comes from a linear map that conjugates f to g. (Sections 5 to 8.)
4. Let (N,d) = (2,3). The quadratic form Σ κ_i²/det B_i on first order scale factors, the global residue theorem and the Baum–Bott formula show that all radial deformations are matched, and a generic f is determined by its fixed points. (Section 9, with exact rank certificates.)
5. Theorem. The multiplier spectrum is generically injective on M_d^N for all N >= 2 and d >= 2. (Claims 1 to 4 for d > N, and issue #16411 for d <= N.)

## How to reproduce

Run `python3 -I verify.py` in this folder. It needs sympy and takes about ten seconds. `check_output.txt` is its output.

What a PASS line means:
- The proof uses these exact certificates: the ranks modulo p = 2^31-1 for N = 2, d = 3, 4, 5 (Claims 1, 2 and 4) and three minors that are polynomials in d-1 (Claim 1).
- The other checks are samples of statements that are proved in `proof.md` for all parameters. They include the ranks for d = 6 and 7, Proposition 2.1 for every character class for twelve pairs (N,d-1), and the bilinear form of Section 3.4 for 5 <= d-1 <= 30.
- The general cases of Claims 1 and 2 (N = 2 with d >= 6, and N >= 3) rest on the written proof in Sections 2 and 3. This is the most technical part. A reader who wants to check it should start with Proposition 2.1 (c) to (e) and Section 3.4 (II).
- Claim 3 and Claim 5 are proved in `proof.md`. The program tests only intersection numbers for Claim 3 and does not test Claim 5.

`src/fiber_search.py` is an independent numerical search for N = 2. It looks for other maps with the same fixed-point spectra as a random map. It found 39 solutions for d = 3 and 10 for d = 4, and all of them are conjugate to the given map (`runs/`). This is a test and not a part of the proof.

## Closest earlier results

- Public issue #16411 (gitchw): generic injectivity for 2 <= d <= N from fixed points. It leaves d > N open. These tools appear there too: fixed lifts, interpolation at the fixed points, radial deformations, the special family x_i A_i(x^(d-1)) with its normalization, and the separation into characters of sum d-1 and 2(d-1). New here are all d > N, and the second order argument, the count of matched radial directions, the surface of pairs, and the quadratic form for (2,3).
- The case (2,2), with its meaning for quadratic self-maps of the plane (Guillot and Ramirez, arXiv:1902.04433), belongs to #16411 and is not claimed here.
- Ji and Xie, arXiv:2309.15382: the case N = 1, and the question for N >= 2.
- Gauthier, Taflin and Vigny, arXiv:2305.02246, Corollary 2.4: generic finiteness for all N.
- Twin vector fields: Ramirez, arXiv:1508.02413 (a generic quadratic vector field on C^2 has exactly one twin), and Llibre and Valls, Bull. Braz. Math. Soc. 53 (2022), 295-306 (degree n > 2, generic fields have no twins, known to us from the abstract in a search result only). They treat affine vector fields, and twins share their singular points by definition. So they do not give the plane case here.

## What stays open

- Whether fixed points alone suffice for d > N when (N,d) ≠ (2,3).
- An explicit description of the open set U, and of the pairs of different classes with equal spectra outside it.
