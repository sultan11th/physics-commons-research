# A slowly decaying scalar mode for every rotating subextremal Kerr-de Sitter black hole

**Result.** The answer to the question is yes. For every subextremal triple (Lambda, m, a) with Lambda > 0, m > 0 and a != 0 there are infinitely many scalar quasinormal modes
sigma with -kappa_-/2 < Im sigma < 0. So beta < 1/2 on the whole parameter region. The modes are exact and smooth across the event and the cosmological horizon. The full proof is in `proof.md`.

## Claims
1. **Geometry (proved, Section 1).** The co-rotating equatorial photon orbit r0 exists for every triple. The radial potential of the orbit factorises as A r (r + 2 r0)(r - r0)^2, and both the radial and the
   angular problem have a single barrier or well in a strong monotone sense (condition (C)).
2. **Inequality (proved, Section 2).** The Lyapunov exponent lambda of this orbit satisfies lambda < kappa_- for every subextremal triple with a != 0. The proof uses hand algebra and two exact Sturm root counts.
3. **Separation (proved, Section 4).** With omega = k/L + delta and K = k^2 b^2 l^2/L^2 + k tau, the separated equations become transport equations with a second order perturbation of size 1/k. Their symbols are affine in (delta, tau).
4. **Transport theorem (proved, Section 3).** For operators z d/dz + e + h(-(zeta/2) w d^2/dz^2 + ...), zeta = i or 1, on an interval that ends at horizons, the exact smooth solutions are governed by an n x n matrix diag(e + j) + O(h).
5. **Exact modes (proved, Section 5).** For all integers j, j' >= 0 and all large k there is an exact mode sigma = k/L + lambda((j' + 1/2) - i(j + 1/2)) + O(1/k).
6. **Answer (proved).** Claims 2 and 5 with j = j' = 0 give infinitely many modes in the strip -kappa_-/2 < Im sigma < 0.

## How to reproduce
`python3 -I verify.py` runs in about 40 seconds on one core and exits with 0 only if all claims pass. `python3 -I verify.py 2 5` runs only the claims 2 and 5. The saved output is `check_output.txt`.
- Exact and part of the proof: the polynomial identities and the Sturm counts under claim 2.
- Exact tests of proved statements: claim 1 (150 random rational triples with Sturm sequences) and the symbolic part of claim 3.
- Symbolic checks for claim 4: the differentiated equation (3.1), the energy identity with its coefficient K, and the recursion at the horizons.
- Numerical illustrations of proved statements: the 60-digit tests in claims 2 and 3, the model computations in claim 4 (the matrix M and the key bound (3.4)), and claims 5 and 6. They are not used in the proof. Claim 5 includes a direct integration of the original separated equations, which shares no formula with the conjugated form.
- Each claim has a negative control.
- `src/grid_test.py` with `runs/`: grid dependence of the mode solver (`python3 -I src/grid_test.py verify.py 40`).

What is not machine checked. Sections 3 to 5 of the proof are a written analytic argument. The program checks their algebra, but not the estimates, the limits or the continuity arguments. These need a human reader. Section 3 is the part to read first.

Limits of the numerics. The mode solver works in double precision. The largest rc/rC that it resolved in the tests here is 40. This is a limit of the solver, not of the theorem. At (rC, re, rc) = (1, 1.05, 200) its values change with the grid between 0.44 and 0.52, so this geometry is not used as evidence. The proof covers it.

## Closest earlier result
Dias, Eperon, Reall and Santos, arXiv:1801.09694, Section IV.2, give the formula for lambda, the WKB frequencies, and a plot with lambda/(2 kappa_-) <= 1/2. They also remark that corrections are of order 1/|m| at a fixed background.
New here are a proof of the inequality on the whole region and a proof that exact modes exist, with an error bound, for every subextremal triple. Dyatlov, arXiv:1101.1260, proved a quantisation condition for small a only.
The lattice form of the modes is classical for Schroedinger operators near a nondegenerate critical point of the potential (see Remark 4 in Section 6 of the proof, which also says why those theorems do not apply directly).

## What stays open
- No uniformity in the parameters. The smallest admissible k is not estimated and may grow near extremality or for small Lambda m^2. The question does not ask for uniformity.
- Gravitational perturbations.
- Generic blow-up in H^1_loc at the Cauchy horizon. This also needs that a mode is excited and that its singular branch is present.
