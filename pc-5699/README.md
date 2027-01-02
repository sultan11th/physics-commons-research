# Conditional exact formula for the backbone three-point constant on the critical Potts branch

**Result.** For `1/2 < g < 1`, `sqrt(Q) = -2 cos(pi g)`,

    R_BB(g) = sqrt(2) |C_im| | sin^3(pi w) - (2 sin^2(pi g) cos(pi g)/(pi g)) J | / | cos(2 pi w) - sin(2 pi w)/(2 pi w) |^{3/2}

* `w` is the solution of `sin(2 pi w) = (w/g) sin(2 pi g)` in `(1/2,1)` other than `w = g`. This is the known backbone exponent equation.
* `C_im` is the imaginary DOZZ constant `C(g,alpha)` at `alpha = (sqrt(g) - 1/sqrt(g))/2 + w/(2 sqrt(g))`.
* `J` is the finite part of `int_0^oo cosh(t) sinh(w t)^3 / (sinh(g t) sinh(t)^2) dt`. An absolutely convergent form for the whole branch is in `proof.md`, Section 0.

| Q | 1 | 1.5 | 2 | 2.5 | 3 | 3.5 | 4 |
|---|---|---|---|---|---|---|---|
| formula | 1.277148 | 1.240902 | 1.219379 | 1.205180 | 1.195452 | 1.189093 | 2^(1/4) (limit) |
| Monte Carlo, arXiv:2511.10393 | 1.2771(4) | 1.2401(1) | 1.2188(6) | 1.2063(2) | 1.199(2) | 1.194(2) | 1.19(2) |

No number in the formula is fitted. The constant differs from the DOZZ form by the term with `J`. That term comes from marked sites that are connected only through bridges.

**Status.** This is a conditional derivation, so it is submitted as a partial result. The formula answers the question for all `1/2 < g < 1` if the two hypotheses (H1) and (H2) below hold. They are not proved here. The formula agrees with the published simulation at `Q = 1`, but differs from it by about 8 quoted errors at `Q = 1.5` and about 6 at `Q = 2.5`. If those errors are right, the formula is refuted there and (H1) or (H2) fails. This is not decided.

## How it is derived

1. An exact identity for planar maps gives the third derivative of the partition function of bridge-free components in the number of their sites. It is a residue at the branch points (the whole-cluster term) plus one contour integral (the bridge term).
2. The self-dual FK-decorated map is solved exactly for every coupling. The critical point is `h_c^-2 = 4 (4 + 2 sqrt(Q)) u`, and the scaling form near it is proved.
3. In the scaling region both cubic terms and the two-point sum are evaluated in closed form. The response equation reproduces the published backbone exponent equation.
4. The Liouville factor is removed with a factorization lemma and the known product identity of the DOZZ and imaginary DOZZ constants. The same steps give the known FK constant `sqrt(2) C_im(w=1/2)`, including the `sqrt(2)`.

## Claims

1. Exact map identity (Theorem 1). Proved in `proof.md`. `verify.py` compares it in exact rational arithmetic with all rooted planar maps with at most 6 edges. The version without the contour term fails.
2. Exact solution of the FK-decorated map (Theorem 2), and the leg of the response equation exists exactly for the roots of the backbone equation (Lemmas 10 and 11). Proved in `proof.md`. `verify.py` compares the solution with a direct iteration of the map recursion at three values of `g`, tests the scaling constants, tests the response equation on both sides of the cut and counts the roots on a grid.
3. Closed forms of the cubic vertex and of the two-point sum, vanishing of every vertex with a translation leg, and vanishing of the mixed two-point term of the translation leg and the `omega` leg. Proved in `proof.md` (Lemma 12). `verify.py` compares with direct complex contour integrals. Changed weights of the contour term and a shifted `omega` fail.
4. The calculation for whole clusters matches the published digits of the FK constant at `Q = 1, 2, 3`, and the DOZZ product identity holds at the backbone charge (numerical test of a published identity).
5. The values of the formula in the table (rounded to nearest), computed with two evaluators, the limit `2^(1/4)` at `g = 1` (automatic, see below), and finite values at the two removable points. This claim does not test agreement with the simulation, which is only printed.
6. Numerical evidence only, not a proof. On the exact map at finite coupling the fitted amplitude ratio of triples and pairs agrees with the closed form within 2 percent at `Q = 1` and `Q = 2`, with the predicted signs. This holds for the fit used, which was chosen after a scan. Among the scanned fits with small residuals the ratio over the closed form has the median 0.993 at `Q = 1` (range 0.985 to 1.005) and 1.002 at `Q = 2` (range 0.745 to 1.371, half of them in 0.998 to 1.011). At `Q = 0.382` the same fit is 4 percent off and is reported outside the claim. A mixed term left free in the fit is compatible with zero within 5 percent of the leading term. With data in quadruple precision and up to 36 terms (reported outside the claim) the ratio over the closed form is -0.9985 at `Q = 1`, 1.0001 at `Q = 2` and -0.9964 at `Q = 0.382`, where the predicted signs are -, + and -. This agreement depends on the assumed exponents. When the legs of the next, complex roots are added to the fit, the amplitudes are no longer determined by the data. Details are in `proof.md`, Section 4.5.

Reproduce with `python3 -I verify.py` inside this folder (mpmath and numpy, about one minute). The output is in `check_output.txt`.

## What the result rests on

* (H1) On the map: up to contributions that give no more singular nonanalytic term, the backbone response near the critical point is a combination of the translation leg `w = g` and the leg with the exponent `omega`, and the amplitude of the `omega` leg is not zero. The translation leg drops out (Lemma 12). The amplitude of the `omega` leg cancels. This was tested on the exact map (claim 6) and is not proved. Here `omega` is the `w` of the formula.
* (H2) On the continuum limit: the limit in the question exists and is conformally covariant, and the block sums of the critical decorated map converge to those of a quantum sphere decorated with this limit. This is the standard coupling to two-dimensional gravity, and it is open for the backbone. In particular the existence of the limit, also at `Q = 1` on the square lattice, is assumed and not proved. For whole FK clusters the constant found in this way is a theorem for CLE (arXiv:2107.01788). Under (H2) the factorization into plane constant and Liouville constant is proved (Lemma 15).

**Open.** Proofs of (H1) and (H2). The missing step for a theorem about CLE is the law of the masses of the bridge-free parts of a CLE gasket on a quantum disk. 

**Disagreements with simulations.** The formula agrees with the published value at `Q = 1`. It is about 8 quoted errors above the published value at `Q = 1.5` and about 6 below at `Q = 2.5` (relative differences below 0.1 percent). This is not explained. The same published simulation reproduces the exact FK constants at these `Q` within one quoted error. Our own simulation agrees at `Q = 1`, but it missed its preset 3 standard error rule at `Q = 1.5` (3.75) and adds nothing there or at `Q = 2.5`. `verify.py` prints it as a report outside the claims.

**The two ends of the branch.** The limit `2^(1/4)` at `g = 1` is automatic, because the coefficient of `J` vanishes there and the formula reduces to the FK constant. It does not test the bridge term. For `Q -> 0` the formula grows like about `0.66 Q^(-1/4)` (numerically). The power is the one expected from a heuristic count of one extra cycle on a tree.

**Definition used.** As in the question, only bridges are deleted, so a component may contain parts that are joined at a single vertex. The map identity uses the same definition.

## Closest earlier results

* arXiv:2511.10393 (Li, Deng, Jacobsen, Salas) defines `R_BB`, gives Monte Carlo values and states that it is "presently unclear by which means a formula for R_BB(g) could possibly be derived". New here: the formula and its derivation.
* arXiv:2107.01788 (Ang, Cai, Sun, Wu) proves the FK formula and says of the backbone observable that "It would be interesting to derive the three-point function for this observable". New here: this function.
* arXiv:2604.05503 gives the constants of all fields `V_(r,s)` in loop models. The backbone is not among them.
* arXiv:2410.06419 and arXiv:2309.05050 give the backbone exponent. It is recovered here, not new.
* The value `2^(1/4)` at `Q = 4` is public in issue 3773 (with arXiv:2612.35178). It is used as a check.

## Files

`proof.md` derivation. `verify.py`, `check_output.txt` checks. `src/mc.c`, `src/condense_mc.py` simulation. `src/response.py` exact response on the map, with data in `runs/response_Q1.txt`, `runs/response_Q2.txt` and `runs/response_g0.6.txt`. `src/response_quad.cpp` the same in quadruple precision, with data in `runs/response_quad_*.txt`. `src/response_fit.py` its fits, with every fit listed in `runs/response_quad_fits_*.txt`. `runs/mc_groups.json` grouped simulation averages. `sources.md`, `log.md`, `result.json`.
