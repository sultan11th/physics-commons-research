# The late returns of two opposite neutrino beams have an Airy profile

**Answer: the stated limit is true.** Locally uniformly in real s,

m^{2/3} p_n( m(L_n+b) + d m^{1/3} s ) -> (pi/d)^2 Ai(s)^2,

with m = floor(log n) and the constants of the question. No centre is fitted and nothing is averaged. The error is O(m^{-1/6}), and this order is sharp on every interval of s and for every large n.

## Claims

1. **Exact reduction.** With T = tan(theta/2) and u = exp(in(theta-T)/2) f(T), the matrix problem becomes the real Schrodinger equation f'' + Q f = 0 with an explicit even potential Q and two double turning points T = 1 and T = -1. Proved in Section 1 of `proof.md`. The checker confirms the identities symbolically.
2. **Approximate eigenvectors.** Explicit glued functions have residual, norm and mean value correct up to n^{-1/5} times exp(C(1+|E|)) and powers of log n, exactly when E log(8n) + phi(E) + n(2-pi) is a multiple of 2 pi. Here phi(E) = -E log 2 + 2 arg Gamma((1-iE)/2). Proved in Sections 2 to 4. Tested by the checker.
3. **Spectral measure (Theorem A).** For bounded Lipschitz test functions, the spectral measure of H_n at the start state equals the explicit measure with weights 2 pi rho(e_j)/(L_n+phi'(e_j)) at the points e_j of this rule, up to C n^{-c} for some c > 0. Here rho(E) = 1/(2 cosh(pi E/2)). Proved in Section 5. Tested against exact spectra for n up to 64000.
4. **Airy limit with rate (Theorem B).** The limit of the question holds with error at most C m^{-1/6} on compact sets of s. Proved in Section 6. Tested on the explicit measure for log n from 100 to 100000.
5. **Sharpness (Theorem C).** The mean square of m^{1/6} times the error over an interval I equals (16 pi^3/d^2) (sum over q of cos^2(2qn) K_q) times the integral of Ai^2 over I, up to o(1). The sum is at least K_2 > 0.00218 for every n. Proved in Section 7. The checker proves the enclosures of the constants by interval arithmetic and tests the law, together with the explicit formula for the first two orders of the error.

## What the checker shows and what it does not

A PASS for claim 1 is an exact symbolic check. The enclosures of the constants in claim 5 are proved by interval arithmetic. Everything else in claims 2 to 5 is a numerical test. **Theorems A, B and C rest on the written proof in `proof.md`. Running the checker alone cannot confirm them.**

The tests use criteria taken from the proof, with no fitted threshold. The errors of claim 2 are compared at the proved scale n^{-1/5}. The errors of claim 3 must fall at least like n^{-1/10}. The bound of claim 4 and the allowed distances of claim 5 are computed from the leading terms in (6.6) and (7.2). An earlier version used thresholds chosen after a first run. They were replaced.

The proof has not yet been checked by an outside referee.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, one core, about 15 seconds). The output is in `check_output.txt`. The argument list `1 2` runs only those claims. Each claim has a negative control. Extra test programs are in `src/`, their output in `runs/`. `src/edge_checks.py` takes the path of `verify.py` as its argument.

## Closest earlier result

- The proposal text of this problem (https://github.com/DelicateNorman/bipolar-airy-return, commit 76c68ed9) proves the limit at a fixed return number, the Airy law of the iterated limit, and a sufficient spectral test that it calls "not established here". It also bounds the nonzero harmonics by Poisson summation. Section 6 follows that idea.
- Le Floch and Pelayo (arXiv 1607.05419, Conjecture 4.8) conjecture a quantization rule of this type for Toeplitz operators on compact sets of the scaled energy. The open problem list arXiv 1804.03737 asks for such rules.
- arXiv 2610.39387 postulates the same Gamma function powers for repeated passages in a trilinear model.

New here: the proof of the spectral approximation for this matrix with the weights and with energies up to c log n, the simultaneous limit itself, the rate, and its sharpness.

## What stays open

Nothing of the stated question. The answer refers to the text of proposal issue 11265 as it stood on 2026-12-28 at 08:15 UTC.

The energy window c_0 log n of Theorem A is small in practice, because the error constants grow like exp(C|E|). In tests at |E| near 8 the mean value of the glued mode is still off by 0.1 to 1.6 at n = 64000 and 512000. This does not affect the limit, because energies outside the window carry total weight O(n^{-c}).

Not done: explicit values of c, C and n_0, and a proof that no eigenvalue of very small weight lies between the points of the rule. The general rule for Toeplitz operators is not proved here. At accessible n the Airy law is not yet visible, because m^{-1/6} is slow.
