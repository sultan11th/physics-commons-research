# A DEC black hole whose fastest photon period is shorter than its photon ring

**Answer: no, the bound fails.** There is an explicit family of asymptotically flat, circular, stationary, axisymmetric, reflection symmetric black holes with a regular
connected horizon and smooth exterior. Every member obeys the dominant energy condition (DEC) at every exterior point. The prograde null branch Omega_+ has a unique global maximum,
on a circular null geodesic. There the period T = 2 pi/Omega_+ is shorter than the circumference L = 2 pi sqrt(C) once the core of the family is thin enough, and T/L -> 0.

**Construction.** Take a static black hole with a shell of matter (zero radial pressure) around its photon sphere r = 1, so g0 = -A^2dt^2 + dr^2/B + r^2 dOmega^2.
Add a thin circular light beam on the photon ring: g = g0 + h r^2 sin^2(theta) (dphi - W dt)^2 with W = A/(r sin(theta)). Then Omega_+ = A/r is unchanged for every h, but C = r^2(1+h) grows.
The profile h is logarithmic with strength 1/100 and core radius d. The DEC holds for all 0 < d < 1 with the same background, the same mass and the same strength.

**Limits of the example.** T < L needs an extremely thin core: ln(1/d) above about 918.5, with d in units of the ring radius (floating point value for the explicit member, proved for ln(1/d) >= 961).
This is far below any physical length for an astrophysical hole, so the example settles the mathematical question in classical general relativity and is not an astrophysical model.
The ring then lies in a toroidal ergoregion that is separate from the horizon. The matter is given by its stress tensor, not by a field theory. Stability is not studied.

**Question.** It was proposed in Physics Commons issue 13672.

## Claims

1. The Einstein tensor of the ansatz has the closed form of Lemma 1 in `proof.md`, for general functions (symbolic check).
2. The background is a black hole with Schwarzschild ends (m1 = 541/3000, M = 389/600), its A/r has a unique maximum at r = 1, and 9.789 <= 1/A(1)^2 <= 10.602.
3. For every 0 < d < 1 the DEC (and the strong energy condition) holds everywhere outside the horizon. This is proved in `proof.md`. The program checks every constant of the proof with intervals and
   tests both conditions directly from the metric at 1010 sample points of the beam, down to d = exp(-4200), and at 90 points of the shell.
4. T/L = 1/(A(1) sqrt(1+h0)) with ln(7/(10d)) <= 100 h0 <= ln(1/d)+5/2. So T < L for every ln(1/d) >= 961, T/L <= 0.982 at d = exp(-1000) and T/L <= 0.497 at d = exp(-4200).
5. T/L <= 33/sqrt(ln(1/d)), so the infimum of T/L is 0. No bound T >= cL with c > 0 follows from the DEC.
6. The same holds, with both energy conditions, for a horizon of nonzero angular velocity.

## Reproduce

`python3 -I verify.py` (sympy and mpmath, about one minute on one core). Output of the last run: `check_output.txt`. The negative controls (beam too strong, wrong profile slope, strong dragging, thick core) must fail, and they do.

## Closest earlier results

- Peng and Liu, arXiv:2612.07848, prove T >= L for Kerr-Newman and for Gurses-Gursey rings with nonnegative density. They write that the conjecture "under the standard energy conditions remains open".
- Newton, Zenodo 25165003, has black holes with T/L -> 0 and positive density at the ring. It states that no global energy condition is imposed, and its static members violate the null energy condition.
- Bunel Horriere, Zenodo 25117553, has static examples with T/L -> 0 in which all four energy conditions fail inside a distant shell.

New here: the DEC holds in the whole exterior together with T < L, and T/L -> 0 under the DEC. The beam construction is also new to our knowledge.

## What stays open

- The largest possible core for a violation. We did not look for it.
- Whether the bound holds under the DEC plus further assumptions (no ergoregion around the ring, a specific matter model, stability) is open.

Files: `proof.md`, `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `src/` (derivation scripts, parameter scan, and `seeds.py`, which repeats the direct tests with other random seeds: `python3 -I src/seeds.py verify.py 100`), `runs/` (their output).
