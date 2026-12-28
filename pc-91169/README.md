# Uniform second order bias of sequential ABOBA for 3D central-plus-transverse DPD

**Answer to the question: Yes.** The setting is the stated one: $`N=25`$, $`d=3`$, $`L=(25/3)^{1/3}`$, $`r_c=1`$, $`a=25`$, $`\lambda=1/2`$, $`\beta=1`$, sequential pair sweep in lexicographic order.

**Theorem.** There are $`h_*\gt 0`$ and $`C\lt \infty`$ such that for every friction $`\gamma\ge1`$ and every step $`0\lt \Delta t\le h_*`$ the ABOBA chain has exactly one invariant probability measure $`\mu`$ on the reduced phase space, and $`\|\mu-\mu_\beta\|_{TV}\le C\,\Delta t^2`$.

So $`|\mu(\psi)-\mu_\beta(\psi)|\le2C\|\psi\|_\infty\Delta t^2`$ for every smooth $`\psi(q)`$, uniformly in $`\gamma\in[1,\infty)`$, in $`\Delta t`$ and in $`\mu`$. One can take $`\Delta t^*=\min(h_*,\Delta t_0)`$. The full proof is in `proof.md`.

The result is stronger than the question in three ways. Existence and uniqueness of $`\mu`$ are proved for small steps and not assumed. The bound holds for all bounded observables on phase space. The constant depends on $`\psi`$ only through $`\|\psi\|_\infty`$.

## Idea of the proof

1. Seen at the midpoints the chain is $`P=OV`$. The noise sweep $`O`$ preserves $`\mu_\beta`$ exactly, and $`V`$ is one velocity Verlet step. The energy error of $`V`$ is $`\Delta t^3\sum_mw_m+O(\Delta t^4)`$, where $`w_m`$ is odd in the relative velocity of pair $`m`$ and vanishes with the cutoff function.
2. An auxiliary chain with friction of order one and rare velocity jumps has a spectral gap over a time of order one. This uses drift, minorization, and the fact that every configuration has an active pair.
3. A comparison argument transfers this gap to every $`\gamma\ge1`$. The solution $`f`$ of the Poisson equation satisfies $`\|f\|\le CM`$ with $`M=\min(\Delta t^{-2},\gamma/\Delta t)`$, and its dissipation is at most $`CM`$.
4. The bias equals $`\Delta t^3\sum_m\langle f,w_m\rangle+O(\Delta t^4\|f\|)`$. Since $`w_m`$ sees only the part of $`f`$ that the friction of pair $`m`$ damps, this is at most $`C\Delta t^2`$ for every $`\gamma`$.

## Claims

1. The theorem above. It rests on the written proof. `verify.py` only runs a numerical consistency test of the statement on two three-particle models in one dimension. That test is evidence only.
2. Geometry: every configuration has a pair closer than $`0.8603`$, so with $`b\gt 0.057`$. A connected group of $`m\ge2`$ particles can be gathered at a point within $`0.8780`$ of any chosen other particle. Exact rational arithmetic.
3. Local energy error (Lemma 2), tested for $`N=25`$, $`d=3`$ with 50 digits.
4. Gaussian estimates for the 300-pair sweep (Lemmas 4, 5, 6), proved in `proof.md` and tested in floating point.
5. Friction comparison (Proposition 10) in finite dimension with explicit constants, tested on random instances. The full version is proved in `proof.md`.
6. Constants of the jump kernel, covering constant, and at most 24 climbs in relative speed (Section 8), proved in `proof.md` and tested numerically. The closeness of the final map of the minorization to the identity (Lemma 17) is tested by simulation of the stated system.

## How to reproduce

`python3 -I verify.py` in this folder. It needs numpy, scipy, sympy and mpmath, runs for about four minutes on one core, and exits with 0 only if all claims pass. The output is in `check_output.txt`. Each claim has a negative control.

## Accuracy of the test for claim 1

- The largest values of $`|\text{bias}|/\Delta t^2`$ in the first model ($`0.385, 0.417, 0.378`$) come from $`\gamma=10^9`$. For $`\gamma\ge10`$ a higher Hermite order (16 or 20 in place of 10) changes the bias divided by $`\Delta t^2`$ by at most $`0.06`$ (`runs/bias3_*_check.log`).
- The rows with $`\gamma=1`$ converge slowly in the Hermite order. At $`\Delta t=0.1`$ the orders 10, 24, 32, 40 give $`0.210, 0.301, 0.327, 0.339`$ (order 10 in `check_output.txt`, the others in `runs/bias3_L2.1_nq48_*_gamma1.log`). Direct simulation (`src/mc3.c`, `runs/mc3_gamma1.log`, four runs per step) gives $`0.342\pm0.003`$. At $`\Delta t=0.05`$ it gives $`-0.190\pm0.016`$, and the order 24 gives $`-0.219`$. An earlier version used order 10 and had a truncation error of about $`0.13`$ at $`\gamma=1`$, $`\Delta t=0.1`$. The checker now uses order 24 for the steps $`0.1`$ and $`0.05`$ and order 16 for $`0.025`$. These rows carry a truncation error of about $`0.04`$ where it was measured, and it can be up to about $`0.1`$. The row at $`\Delta t=0.025`$ was not compared with a simulation.
- At $`\gamma=1`$ the bias changes sign between $`\Delta t=0.1`$ and $`0.05`$. The quotient still changes between $`0.05`$ and $`0.025`$. So the asymptotic range starts below $`0.05`$ there.

## Numerical evidence outside the checker

These runs support the statement. They are not part of the proof.

- `src/mc25.c` simulates the stated system. The observable $`|\nabla U|^2-\Delta U`$ has mean exactly 0 under $`\mu_\beta`$, so its time average is the bias. At $`\gamma=1`$ the bias divided by $`10^6\Delta t^2`$ is $`-6.67\pm0.12`$, $`-6.58\pm0.23`$, $`-5.73\pm0.86`$ for $`\Delta t=0.014, 0.01, 0.005`$ (one standard error, weighted mean of 2, 3 and 7 independent runs with different seeds, `runs/mc25_gamma1.log`).
- A shorter scan for $`\gamma=1, 10, 10^3, 10^6`$, with one run per pair of step and friction, is in `runs/mc25_scan.log`. For $`\Delta t=0.04`$ the step is outside the asymptotic range and the bias is much larger. The mean of $`|\nabla U|^2`$ differs strongly between some runs, for example at $`\Delta t=0.02`$ between $`\gamma=10`$ and $`\gamma=1000`$. This may come from slow changes between particle arrangements. So the scan is a rough test only.
- `src/bias3.py` solves the Poisson equation for the two small models on finer grids (`runs/bias3_L*.log`). Rows with `info=15` did not converge and are not used.
- The first version of the test for claim 1 failed. It used coarse grids, one estimator, and a guessed bound of 1 for the constant. The failure was a grid error that does not depend on $`\Delta t`$. The present test uses finer grids and two estimators, and it tests that the quotient does not grow when $`\Delta t`$ is halved.

## What is not claimed

- The constants $`h_*`$ and $`C`$ are not computed. The proof gives no practical step size.
- No convergence rate to equilibrium is claimed, and the leading coefficient of the bias is not given.
- The proof is long. It was written and checked line by line inside one project. It has not been checked by a proof assistant or by an outside referee.

## Closest earlier results

- B. Leimkuhler, C. Matthews, G. Stoltz, arXiv:1308.5814, Theorems 2.16 and 2.21. Second order bias for Langevin splittings with constant friction, for fixed $`\gamma`$ or for large $`\gamma\Delta t`$, not uniformly between the regimes.
- X. Shang, arXiv:2005.05260. The ABOBA scheme for DPD, with a formal expansion and no remainder bound. The paper says that it is "highly nontrivial to show the ergodicity of DPD, which has only been demonstrated in the case of high particle density in one dimension by Shardlow and Yan".
- T. Shardlow and Y. Yan, 2006. Geometric ergodicity in one dimension at high density.
- arXiv:2209.09340. Spectral gap for linear kinetic equations with a thermalisation that vanishes on part of the domain.

New here: the bound is uniform in $`\gamma\ge1`$ through all regimes of $`\gamma\Delta t`$, the friction is pairwise, degenerate and compactly supported in three dimensions, and the invariant measure of the discrete chain is shown to be unique for small steps.
