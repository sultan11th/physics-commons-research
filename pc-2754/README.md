# Time delay at partial angular-momentum breaking: in the limit of large blocks the uncoupled shape is never kept

**Question.** GOE blocks J = 0..Jmax are partly coupled with strength Omega, and one channel enters through J = 0. Is the time-delay density
P_Omega(tau) equal to P0(tau/n)/n for some constant n? The source (arXiv:2203.13598, Supplement V.2.2) assumes this form and says: "At finite Omega, it is not
entirely clear that the distribution of time delays will have the same form, but for simplicity we make this assumption."

**Answer. No, in the limit of large blocks, for every 0 < Omega < infinity and every Jmax >= 1.** In this limit the delay is, in law,
tau = t_H u(theta) / (p* chi2_3), with t_H = 2 pi hbar rho0 and three independent factors. Here p* is the weight of a level in the J = 0 block, size biased. The limit law P_Omega is
a scale mixture of P0, and it is a rescaled P0 only if p* is constant. We prove that p* has a bounded density at every finite nonzero coupling.

## Claims (G = (1+Jmax)^2)

1. **Limit law.** The law of tau converges as the block size grows, to P_Omega(tau) = E[p* P0(p* tau)]. The phase is independent of p* and chi2_3. The proof holds for every Jmax, every
   Omega and every channel strength kappa (kappa = 1/4 in the problem).
2. **Weight law.** An exact finite-size formula for the density of the block weights. In the limit the density is smaller than any power of the smallest weight. For Jmax = 1
   the bound contains exp(-(pi^2 Omega^2/32)(q/p + 9p/q)) with q = 1-p. For large Omega the weights concentrate at p = 1/G: the mass outside a fixed neighborhood is at most C exp(-c Omega^2).
3. **No rescaling.** No constant n works. The distance Delta(Omega) to the best rescaled P0 (largest difference of distribution functions) is positive, and the
   value at finite block size converges to it. So the misfit is not a finite-size effect.
4. **Mean and narrow-resonance tail.** The mean is G t_H at every Omega > 0. The tail exponent stays 5/2, and P_Omega/P0 tends to T(Omega) = E[(p*)^(-3/2)], which is finite and strictly
   larger than G^(3/2). So every rescaled form with n <= G underestimates the tail.
   Order of limits: this is the tail of the limit law, block size to infinity first and tau to infinity second. The exchange of the two limits is not proved.
5. **Limits of the coupling.** For Omega to 0 the bulk returns to P0, but T(Omega) diverges. For Omega to infinity the rescaled form with n = G is recovered, and T tends to G^(3/2).

Claims 1 to 5 are proved in `proof.md`. `verify.py` checks the exact identities and tests the statements by simulation.

## Size of the departures (numerical, extrapolated in 1/block size)

`n fit` is the best rescaling constant in the sense of Delta. The best fit is made to the limit law built from the simulated weights.
The values come from a fit quadratic in 1/n to 7 to 10 block sizes for each row (Jmax = 1: n from 20 or 50 up to 200, 240, 300 or 400. Jmax = 2: 18 to 140. Jmax = 3: 12 to 80). The errors are the statistical error of this fit plus its change when a cubic term is added.
A fit linear in 1/n is rejected by the data (for Jmax = 1 and Omega = 0.3 its chi square is 52 for 5 degrees of freedom, against 2.7 for 4 with the quadratic term). An earlier version of this table used the linear fit and gave T too low, by 6 percent at Jmax = 3 and Omega = 0.3 and by at most 2 percent elsewhere.
Levels are taken from |E| < 4 level spacings of block 0. At finite n the value of T depends on this window: against |E| < 2 it is higher by 1.06, 0.25 and 0.12 percent at n = 20, 40, 80 (errors 0.06, 0.06, 0.09, Jmax = 1, Omega = 0.3, `src/window.py`). This falls about like 1/n^2, which the quadratic term absorbs. All numbers, errors and raw values are in `runs/table.json`.

| Jmax | Omega | rel. variance of p | Delta | n fit | tail factor T | T/n^(3/2) | T/G^(3/2) |
|---|---|---|---|---|---|---|---|
| 1 | 0.05 | 2.637 ± 0.007 | 0.016 ± 0.002 | 1.18 ± 0.02 | 79.2 ± 0.3 | 61.9 | 9.90 |
| 1 | 0.1 | 2.294 ± 0.006 | 0.0260 ± 0.0003 | 1.33 ± 0.01 | 40.5 ± 0.2 | 26.4 | 5.07 |
| 1 | 0.2 | 1.718 ± 0.006 | 0.0384 ± 0.0002 | 1.70 ± 0.01 | 21.6 ± 0.1 | 9.73 | 2.70 |
| 1 | 0.3 | 1.289 ± 0.008 | 0.0414 ± 0.0003 | 2.05 ± 0.01 | 15.6 ± 0.1 | 5.30 | 1.95 |
| 1 | 0.6 | 0.591 ± 0.002 | 0.0313 ± 0.0003 | 2.85 ± 0.01 | 10.4 ± 0.1 | 2.15 | 1.30 |
| 1 | 1 | 0.2619 ± 0.0009 | 0.0179 ± 0.0002 | 3.39 ± 0.01 | 8.90 ± 0.01 | 1.42 | 1.11 |
| 1 | 1.5 | 0.1256 ± 0.0007 | 0.0097 ± 0.0002 | 3.68 ± 0.01 | 8.40 ± 0.01 | 1.19 | 1.05 |
| 1 | 2 | 0.0730 ± 0.0004 | 0.0060 ± 0.0002 | 3.81 ± 0.01 | 8.23 ± 0.01 | 1.11 | 1.03 |
| 1 | 3 | 0.0333 ± 0.0007 | 0.0028 ± 0.0002 | 3.91 ± 0.01 | 8.10 ± 0.01 | 1.05 | 1.01 |
| 1 | 4 | 0.0189 ± 0.0006 | 0.0017 ± 0.0003 | 3.95 ± 0.01 | 8.06 ± 0.01 | 1.03 | 1.01 |
| 1 | 6 | 0.0082 ± 0.0004 | 0.0007 ± 0.0003 | 3.98 ± 0.01 | 8.02 ± 0.01 | 1.01 | 1.00 |
| 2 | 0.1 | 6.1 ± 0.2 | 0.0336 ± 0.0006 | 1.44 ± 0.02 | 506 ± 6 | 293 | 18.8 |
| 2 | 0.3 | 3.10 ± 0.09 | 0.0625 ± 0.0005 | 2.86 ± 0.04 | 84.4 ± 1.3 | 17.4 | 3.12 |
| 2 | 1 | 0.489 ± 0.005 | 0.0290 ± 0.0005 | 6.88 ± 0.05 | 32.2 ± 0.1 | 1.79 | 1.19 |
| 2 | 2 | 0.127 ± 0.002 | 0.0098 ± 0.0002 | 8.31 ± 0.04 | 28.3 ± 0.1 | 1.18 | 1.05 |
| 2 | 4 | 0.031 ± 0.003 | 0.0028 ± 0.0004 | 8.82 ± 0.04 | 27.3 ± 0.1 | 1.04 | 1.01 |
| 3 | 0.3 | 5.41 ± 0.05 | 0.0757 ± 0.0004 | 3.51 ± 0.03 | 298 ± 6 | 45.3 | 4.66 |
| 3 | 1 | 0.709 ± 0.007 | 0.0372 ± 0.0005 | 11.25 ± 0.05 | 80.8 ± 0.3 | 2.14 | 1.26 |
| 3 | 2 | 0.170 ± 0.004 | 0.0127 ± 0.0002 | 14.37 ± 0.06 | 68.0 ± 0.2 | 1.25 | 1.06 |
| 3 | 4 | 0.0394 ± 0.0006 | 0.0035 ± 0.0002 | 15.60 ± 0.07 | 65.0 ± 0.1 | 1.05 | 1.01 |

Reading: the bulk misfit is at most 0.08 in the distribution function, so a fit of the body can look good. In the tail the fitted curve is too low by the factor T/n^(3/2). This factor is 1.4 to 2.1 at Omega = 1 and grows quickly at weaker coupling. For Jmax = 1 the data follow T close to 3.88/Omega plus a term of order 1 at small Omega, and Omega^2 times the relative variance of p is 0.262, 0.292, 0.299, 0.303, 0.295 at Omega = 1, 2, 3, 4, 6 (errors 0.001, 0.002, 0.006, 0.009, 0.012). The formal limit is 3/pi^2 = 0.304.

## Block size

Jmax = 1, n is the size of the J = 0 block, block sizes are n and 3n. Column A is the distance of simulated delays to the limit form with the weights of that size, column B to the best rescaled P0 (the limit P0).

| Omega | n | A | B |
|---|---|---|---|
| 0.3 | 5 | 0.1192 | 0.0802 |
| 0.3 | 10 | 0.0436 | 0.0564 |
| 0.3 | 20 | 0.0200 | 0.0480 |
| 0.3 | 40 | 0.0094 | 0.0449 |
| 0.3 | 80 | 0.0052 | 0.0431 |
| 0.3 | 160 | 0.0031 | 0.0407 |
| 1 | 5 | 0.1210 | 0.0617 |
| 1 | 10 | 0.0675 | 0.0383 |
| 1 | 20 | 0.0339 | 0.0275 |
| 1 | 40 | 0.0163 | 0.0230 |
| 1 | 80 | 0.0077 | 0.0205 |
| 1 | 160 | 0.0043 | 0.0191 |

Column A falls like 1/n (statistical noise is about 0.001 to 0.002 at the largest sizes). Column B tends to Delta (0.0414 and 0.0179). So the departure is a property of the limit.
The rank correlation between the phase and the other factor also falls like 1/n (0.126, 0.061, 0.033, 0.015 with errors 0.002, 0.002, 0.003, 0.005 at n = 10, 20, 40, 80, Omega = 1). It is absent only in the limit.
The leading size effect is the smaller local density: t_H becomes f t_H and kappa becomes f kappa, with 1-f of order (0.93 Omega^2 + 0.3)/n. The first term is a formal expansion, the second is read off the simulations. So blocks must satisfy n >> Omega^2.

## What is not proved

- The numbers in the table are simulations, not certified bounds. No closed form of the weight law is given.
- The rates in the block size, the 3.88/Omega law and the strong-coupling variance (Section 6 of `proof.md`) are formal expansions, compared with simulation only.
- The tail statement is about the limit law. That block size to infinity and tau to infinity can be exchanged is not proved. Simulated counts of long delays agree with the limit law within about 10 percent.
- The proof treats energies at a fixed number of level spacings from the center while the block size grows.

## Closest earlier result

Ossipov and Fyodorov, arXiv:cond-mat/0411576, Eqs. (11) and (61): the delay law of one channel from the eigenfunction intensity law, in the physics literature. With the intensity p g^2 it gives the formula of claim 1. It contains no
block model and no statement about rescaling. New here: a proof for the block model (including the independence of the phase at imperfect coupling), the weight law, the answer to the rescaling question,
the strict tail inequality, and the two coupling limits. That the mean jumps at any coupling is already noted in arXiv:2203.13598.

## Reproduce

`python3 -I verify.py` (about 35 seconds, one core, needs numpy, scipy, sympy). The simulations are `src/sweep.sh`, `src/tests2.sh` and `src/extra.sh`, the table is `src/table.py`.

What the simulation checks compare, and how strictly:

- The main distance checks of claim 1 (tolerance 0.012) use the mixture law with the measured local density factor f (0.97 to 0.99 at the sizes used), not the pure limit law. This removes the leading finite-size effect.
- The distance to the pure limit law (f = 1) is checked separately. It is 0.072, 0.037, 0.021 at n = 10, 20, 40 for Omega = 1, and 0.012 at n = 40 for Omega = 0.3. With the measured f the distances are 0.007 to 0.008, which bounds the noise.
- The variance factor of the channel vector in the shifted block is checked at two shifts to 4 percent, with about 24000 samples each.
- Claim 3 compares with the value of the separate sweep at the same block size n = 40. The value extrapolated to infinite size is printed next to it.
- A first version tested the independence of the phase at single block sizes with a fixed tolerance and failed there (rank correlation about 0.045). Independence is a statement about the limit. The present check measures the correlation at n = 10, 20, 40, requires it to fall with n, and requires the value extrapolated in 1/n to be below 0.02.
