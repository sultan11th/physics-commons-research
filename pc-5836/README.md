# No C^2 extremal static multi-black holes with positive cosmological constant

**Answer: no.** Let d >= 4, Lambda > 0, Ric(g) = Lambda g with g only C^2 (on and off the horizon), and let K be a hypersurface-orthogonal Killing field that generates a degenerate horizon with compact section (any compact section for d = 4, constant curvature for d > 4). A compact section S means that the flow of K gives a diffeomorphism from R x S onto the horizon. So the generators are not closed. This holds by itself if spacetime is causal near the horizon. `proof.md` (Section 0) shows with a periodic Nariai example why it is needed.

- **Theorem A (local).** Each side of the horizon is exactly extremal Schwarzschild-de Sitter or Nariai, and the two sides fit together to the exact solution. No Taylor expansion, no analyticity and no higher differentiability is used.
- **Theorem B (global).** Let D be a connected, globally hyperbolic, K-invariant region that borders such a horizon and does not cross a horizon of K (K complete). A region that crosses horizons is covered only through those of its parts between horizons that are globally hyperbolic. Then D is an open part of one exact outer, inner or half Nariai region. Its only possible degenerate horizon components are the two opposite ends x -> +infinity and x -> -infinity of that one exact solution, and K is future directed on one and past directed on the other. Three components, or two with the same time orientation of K, are impossible.

**How to read the two ends.** The exact extremal Schwarzschild-de Sitter outer region already has two horizon ends. That is the known solution and not a new multi-black hole. If one counts these two ends as "two components", they are the only example, and it is exact.

**Meaning of "regular connected region".** The question does not define it. We take it as globally hyperbolic. `proof.md` (Section 0) gives a simple cut-and-paste example with four horizon ends, singular at a removed edge. It shows that connectedness alone is not enough and that some further condition is needed. We do not claim that global hyperbolicity is the weakest such condition.

## Idea of the proof
With V = |K| as time the horizon is at t = log V -> -infinity. A C^2 metric has bounded curvature, which forces the gradient of the lapse to be O(V). An energy Phi, built from w, H and the functional Y_m Vol^(1-2/m) - int R, controls the whole nonspherical part, including the transverse-traceless part for d > 4. Exact identities, in which all second derivatives cancel, give Phi' <= Phi/2 near the horizon. So exp(-t/2) Phi does not decrease towards the horizon, while Phi = O(exp(t)) along a sequence. Hence Phi = 0. For the global part, curvature defect tensors solve a homogeneous linear hyperbolic system, and the finite range of x along causal curves excludes a Cauchy horizon.

## Claims
All five are proved in `proof.md`. The program tests the ingredients named here. Its PASS lines are not a proof of Claims 4 and 5.

1. The reduced static equations at C^2 regularity (Lemma 5). Tested on inhomogeneous exact solutions in d = 4, 5 with 50 digits.
2. The two exact energy identities (Lemma 8). Tested on random data on tori, m = d-2 = 2, 3.
3. The coercivity and l = 1 estimates (Lemmas 9 and 10). Tested: constants in exact fractions for d = 4 to 42, the second variation on S^3, and nonlinear constraint data in d = 4.
4. Theorem A. Tested: its energy mechanism on nonlinear nonspherical vacuum solutions in d = 5.
5. Theorem B. Tested: the properties of the exact regions which it uses, d = 4 to 12.

## Reproduce
`python3 -I verify.py` (numpy, sympy, mpmath, about 10 seconds). The output is in `check_output.txt`. Each of the tests of Claims 1, 2 and 5 contains a negative control.

## Closest earlier results and what is new
- Katona and Lucietti, arXiv:2309.04238, Theorem 1: the local statement for analytic metrics. They write: "It is therefore possible that extremal multi-black holes in de Sitter may exist under weaker differentiability assumptions."
- arXiv:2611.11495v1, Corollary 4.14: the local statement for metrics of class C^K(d), K(d) = n_0(d) + floor((d-2)/2) + 26, with smooth horizon, generator and section. Its Discussion leaves the least regularity open.
- A public repository (nikkilkuang, physics-commons-solutions, folder PC-5860) states C^10 uniqueness for rotating horizons in d = 4 with 0 < z < z_*. It says that the proof is omitted, and the static case is not in its range.
- Khuri and Woolgar, arXiv:1710.09669, "Nonexistence of Degenerate Horizons in Static Vacua and Black Hole Uniqueness", Theorem 1(i): no degenerate horizon components in static vacua with Lambda > 0. There K is assumed timelike off the horizon. The question here uses the convention of Katona and Lucietti, where K is only hypersurface orthogonal and is in fact spacelike near the horizon, so that theorem does not answer it. Lemma 3 recovers its local content at C^2 for the sections considered here: K is spacelike on both sides of the horizon, so it cannot be timelike on either.
- New here: C^2 for every d >= 4, no smoothness of horizon or section assumed, and the global exclusion at C^2.

## What stays open
Whether C^2 is the lowest regularity. Sections for d > 4 that do not have constant curvature. Charged and rotating horizons. Regions that are not globally hyperbolic.
