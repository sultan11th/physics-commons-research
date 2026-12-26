# The isolated-rho kink of the large-N pion form factor bootstrap tends to sqrt(2/3)

**Question.** Mixed bootstrap of the vector two-point function, the pion form factor and the pion amplitude (chiral limit, large N), with a spin-one pole at m_rho and all other states above M'. Take M'/m_rho -> inf at fixed n_max, then n_max -> inf. Does the upper kink go to b1~ = b2~ = sqrt(2/3)?

**Answer.** Yes. It is proved, including attainability. The lower kink is the reflected point.

Let lambda_N = 1/(H^{-1})_{00} with H_ij = ((i+j)!)^2, 0 <= i,j <= N, and N = floor((n_max-1)/2). Units m_rho = 1.

1. For every feasible spectrum b2~^2 <= 2/(1 + 2(1-lambda_N)/(1+K_N/M'^2)) + 2/M'^4 with a finite constant K_N. So the limit M' -> inf is at most V(n_max) = sqrt(2/(3-2 lambda_N)).
2. lambda_N <= (pi^{5/2}/8)/sum_{k<=N} 1/(2k+1). So V(n_max) does not increase with n_max and tends to sqrt(2/3). It stays above sqrt(2/3) for every finite n_max, and it is equal for n_max = 2N+1 and 2N+2.
3. At every n_max and every M' > m_rho there are spectra with an exact gap that satisfy all null constraints exactly and come arbitrarily close to V(n_max). So V(n_max) is the exact limit.
4. The data in 3 have b1~ = b2~. For every maximising sequence |b1~ - b2~| <= 2 sqrt((eta + sqrt2/M'^2)/Vup), where eta is the distance of b2~ from the upper bound Vup. So b1~ has the same limit. F -> -F gives the lower kink.
5. For every large M' there is one crossing-symmetric amplitude with an exact gap, a rho of pure spin one, nonnegative partial waves and good Regge behaviour. It satisfies the constraints of all orders and gives b1~ = b2~ >= sqrt(2/(3 + C1/M'^2)). So the two limits commute. This claim is an addition to the answer, not part of it. Claims 1 to 4 do not use it. It rests on Proposition 5.1 of the proof, whose constants are not computed. The checker tests the identities behind that proposition on samples only.

| n_max | 2 | 3, 4 | 5, 6 | 7, 8 | 9, 10 | 11, 12 | 13, 14 | limit |
|---|---|---|---|---|---|---|---|---|
| V(n_max) | 1.41422 | 1.15471 | 1.08516 | 1.05052 | 1.02901 | 1.01402 | 1.00282 | 0.81650 |

(Rounded up, except that the limit is rounded to nearest. Claim 2 gives an upper bound on the rate, not the true rate.)

## Files and reproduction

- `proof.md`: complete proofs. Theorem 1 covers claims 1 and 3, Theorem 2 covers claim 2, Theorem 3 covers claim 4, Theorem 4 covers claim 5.
- `python3 -I verify.py` (needs Python 3 with mpmath, about 30 s, one core). Without mpmath it stops with a message and a nonzero exit code. It prints one line per claim and includes wrong inputs that must fail. Saved output: `check_output.txt`.
- `cert/`: 14 exact rational spectra for n_max = 2..8 at M'^2 = 4 and 10000. The checker tests every equation in exact arithmetic. The spectra are close to the limit, so they contain spins up to 10^150 and masses squared up to about 10^300 (in units of m_rho^2). This is expected. In the limit the heavy states go to infinite mass and infinite spin with J(J+1)/m^2 fixed at the Gauss nodes. For even n_max one more state has a large value of J(J+1)/m^2.
- The number of "exact equations" printed by the checker includes dependent and trivially equal ones. For n_max = 2, ..., 8 the number of independent constraints is 1, 3, 6, 10, 15, 21, 28. So 63 printed equations at n_max = 8 stand for 28 independent ones. `src/constraint_rank.py` computes these ranks. Output in `runs/constraint_rank.log`.
- `src/identities.py`: exact test of the identities of the proof, written separately. Output in `runs/identities.log`.
- `src/lp_check.py`: independent linear programs. Output in `runs/lp_check.log`.
- `src/build_cert.py`: the program that built the spectra.

What the checker does and does not do: the statements for all n_max, all levels and all spins rest on `proof.md`. The checker tests finite cases, the exact spectra, and samples of the estimates.
The linear programs use a finite grid, so they give lower bounds only. For n_max = 3 they lie between V^2 and the proved upper bound. For n_max = 4 they fall below V^2 (1.27778 against 1.33334 at M'^2 = 100), because the last moment needs very large impact parameters that the grid does not contain. The exact spectra in `cert/` reach V there.

## Closest earlier results

- arXiv:2606.19420 finds the kink numerically, gives a limiting theory at sqrt(2/3), and states the convergence as an expectation.
- arXiv:2211.12488 reduces the matching pion-amplitude kink to a moment problem with moments (n!)^2 at infinite gap and argues for the rho share 1/3. The finite-order heavy share 1 - lambda_N is implicit in its eq. (44). The method of claim 1 at infinite gap is theirs.
- arXiv:2612.41357 finds a positive impact-parameter profile given by the Bessel function K_0, and the one-third share of the rho in pion scattering. The measure nu of the proof has the density 2K_0(2 sqrt y).
- The limit lambda_N -> 0 without a rate also follows from the classical theorem on Christoffel functions of determinate measures (M. Perez Riera and J. L. Varona, J. Comput. Appl. Math. 58 (1995) 225-231, eq. (4)). See the remark in section 4 of the proof. The proof does not use it.
- arXiv:2201.11575 has the double-contour positivity method that claim 5 adapts.
- Physics Commons issue 7131 (PC-10339, posted 2026-12-25), Theorem 4.2(c) of its proof, gives a closed-form bound on the rho share of g_{1,0} at every finite gap, when the constraints of all orders are imposed. It tends to 1/3 with an error of order log(M')/M'. With the Cauchy-Schwarz step (2.1) of our proof it implies the upper bound sqrt(2/3) when all orders are imposed first. It does not treat fixed n_max, attainability or the form factor kink. We found it after our proof was finished. Nothing here uses it.
- New: the exact limit V(n_max) at each fixed n_max with a complete proof, a bound at every finite gap for each n_max with an error of order 1/M'^2, a rate in n_max, attainability with an exact gap, the b1 statement, and an all-orders amplitude with an exact gap.

## What stays open

Nothing of the question as stated. Side questions left open: the true decay rate of lambda_N, explicit values of the constants in claim 5, and whether the Beta-function amplitude M_eps is itself positive at all levels without the small correction.
