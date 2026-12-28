# The two effective vacuum tube lengths agree at exactly one length

**Result.** Take the tube of radius one with the cosine law and unit speed. Let $`\ell_s=4D/T`$ be the length from steady transmission and $`\ell_e=\pi\sqrt{D/\gamma}`$ the length from the late escape rate, $`D=2/3`$.
There is exactly one $`L_*\gt 0`$ with $`\ell_e(L_*)=\ell_s(L_*)`$, and $`86.133\lt L_*\lt 86.140`$. For shorter tubes $`\ell_e\lt \ell_s`$. For longer tubes $`\ell_e\gt \ell_s`$. The crossing is transversal.
This answers the whole question. The proof is computer assisted. It is written out in `proof.md`, and its numerical hypotheses are tested by `verify.py`.
The checker works in double precision with rounding allowances derived in advance (Section 2 of `proof.md`). It does not use interval or ball arithmetic. The library functions are tested against 50-digit values, not formally verified. The residuals in the escape certificates go down to about 1e-11 near $`L=86`$ and 1e-17 near $`L=30000`$, so these certificates rest on this rounding model.

## Claims

1. Sums of 75 exponentials approximate the flight kernels. The relative error for the displacement density $`p`$ is below 7.6e-9 on [0, 400000]. The $`L^1`$ errors for the first three time moments are below 5.8e-9, 1.6e-5 and 5e-5 on [0, 33000]. For such kernels the steady and the escape problem have trial functions with closed residuals (Lemmas 1 to 5).
2. $`\Delta=\ell_e-\ell_s\lt 0`$ on $`(0,32]`$ (Lemma 6, 141 monotone steps after the known range $`(0,1/4]`$).
3. $`\Delta\lt -0.0012`$ on $`[32,85.2]`$ and $`\Delta\gt 0.0012`$ on $`[87.1,30000]`$ (28 and 132 cells). On $`[1000,30000]`$ the cells give $`\Delta\gt 0.11`$. Both lengths are analytic in $`\log L`$ in explicit discs, so finitely many lengths control a whole cell (Lemmas 7 and 8).
4. $`0.08\lt L\Delta'(L)\lt 0.17`$ on $`[85.2,87.1]`$, and $`\Delta(86.133)\lt 0\lt \Delta(86.140)`$.
5. $`\Delta\gt 0.1`$ for every $`L\ge30000`$ (Lemma 9). The unknown boundary constant cancels exactly in the estimate.
6. Controls: six wrong inputs are rejected, and direct enclosures at 15 random lengths lie in the bounds of claim 3.

## Reproduce

`python3 -I verify.py` in this folder. It needs numpy and mpmath, one core, about 30 seconds. The output is in `check_output.txt`. The certificate is `kernel_fit.json`. A PASS line covers the numerical hypotheses only. The lemmas are proved in `proof.md`.

Checks that do not use the method of the proof (outputs in `runs/`):

- `src/independent_collocation.py`: direct high-order collocation of the integral equations. All 167 lengths of an earlier scan between 0.26 and 2500 agree with the enclosures (`src/compare_scan.py`).
- `src/monte_carlo.py`: simulation of flights from the definition, for $`L=3`$ and $`L=8`$.
- `src/test_complex_lengths.py`: escape rates at complex lengths stay in the disc of Lemma 7.
- `src/test_tail_identities.py`: the identities and bounds of Lemma 9 at $`L=60`$ and $`L=400`$.
- `src/fit_kernels.py`: the search that produced the fit. The checker does not use it.

## What was known, and what is new

The closest earlier result is the analysis of the proposers, X. Zhang and Z. Cui (https://github.com/DelicateNorman/knudsen-escape-length). They proved $`\Delta\lt 0`$ on $`(0,1/4]`$, a crossing between 86 and 87, that there are finitely many zeros, and that $`\Delta`$ tends to a constant in (0.19555, 0.19556), without a cutoff. They left uniqueness open.
New here are the sign of $`\Delta`$ on all of $`(0,85.2]`$ and $`[87.1,\infty)`$, the derivative bound on the window between, and so uniqueness, together with the location of $`L_*`$ to 0.007.

## What stays open

- The value of $`L_*`$ beyond the interval above, and any closed form.
- Speed distributions, partial accommodation, and other cross-sections.
- A version of the checker in interval arithmetic, and a formal verification of the library functions.
