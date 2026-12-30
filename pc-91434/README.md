# A positively curved tank can have a silent boundary source

**Answer: the statement is false.** For every frequency $`0\lt \lambda\lt 1`$ there is a bounded convex tank with real analytic boundary of strictly positive curvature, and a smooth one-form $`v`$ of total mass one, with $`Sv=0`$ throughout the tank.

The tank is explicit up to one parameter. In the $`(X,Y)`$ plane its radius of curvature is a sum of three Poisson kernels (`proof.md`, Section 1) with $`\gamma=10^{-10}`$, $`\beta=\alpha/10`$ and a value $`\alpha_*`$ strictly between $`3.65\cdot10^{-13}`$ and $`3.75\cdot10^{-13}`$ (numerically $`\alpha_*\approx3.69707\cdot10^{-13}`$). It is a rounded right isosceles triangle with legs almost along the two characteristic directions.

The same tank satisfies the Morse-Smale conditions of Dyatlov, Wang and Zworski, with periodic points of period 3. So their limiting single layer operator $`S_{\lambda+i0}`$ is not injective under their hypotheses, even for a strictly convex domain. They called this injectivity "a curious open problem" (arXiv 2112.10191, remark at the end of Section 7.3).

**Credit.** The reduction of the question to the sign of one number, $`\operatorname{Re}K`$, is due to the proposers of the problem, X. Zhang and Z. Cui (note linked in proposal #14158). `proof.md` reproves it in Sections 2 to 4 because the result depends on it. New here are the convex tank, the error bound of Lemma 7, the certificate and the Morse-Smale property.

## Claims

1. The curves of the family are closed, real analytic and have strictly positive curvature. Proved in `proof.md`, Lemma 1. The program checks the closing identity and the positive weights at the four tanks used.
2. At $`\alpha=3.65\cdot10^{-13}`$, $`\operatorname{Re}K\in[-0.00015,-0.00009]`$. Interval arithmetic.
3. At $`\alpha=3.75\cdot10^{-13}`$, $`\operatorname{Re}K\in[0.0001,0.00016]`$. Interval arithmetic. With claim 2, continuity (Lemma 8) and scaling (Lemma 5) this gives the silent tank.
4. For every $`\alpha`$ between these two values the third iterate of the chess billiard map has fixed points, and all of them are hyperbolic. Interval arithmetic, uniform in $`\alpha`$. The answer to the question does not use this claim. It rests on claims 1 to 3 and `proof.md`. Claim 4 is needed only for the Morse-Smale statement.
5. At $`\alpha=10^{-14}`$, $`\operatorname{Re}K\in[-0.0146,-0.01448]`$. So the negative sign is not marginal. Interval arithmetic.
6. Numerical cross-check, not part of the proof: the original logarithm, integrated against the explicit approximate source at $`\alpha=3.6970650525\cdot10^{-13}`$, $`\lambda=3/5`$, gives a field below $`10^{-6}`$ at five interior points, for a source of mass one.

Here $`K`$ is the constant of the splitting $`s+V(s)=h(s)+U(h(s))+K`$, and the source of mass one with constant interior field has $`Sv=\log(AB/4)+iK`$.

## How to reproduce

From inside this folder: `python3 -I verify.py` (numpy and mpmath, about 30 seconds on one core). It reads `certificate.json`, prints one line per claim and five negative controls, and exits with 0 only if all pass. Saved output: `check_output.txt`.

The certificate is a rational trial function with about 400 poles per tank. The checker does not rerun the fit. Other programs: `src/fit.py` (makes the certificate), `src/test_enclosures.py` (tests every enclosure against 50 digit arithmetic, parts `ops`, `neg`, `strong`, `billiard`), `src/welding_solver.py` (independent solver for $`K`$), `src/billiard_orbits.py` (independent computation of the periodic orbits). Their outputs are in `runs/`.

## What is known and what is new

- Closest earlier result: the note of the proposers, X. Zhang and Z. Cui (https://github.com/DelicateNorman/internal-wave-silent-boundary, version bc16c546, linked in proposal #14158). It contains the reduction to the sign of $`\operatorname{Re}K`$, an energy bound, the interpolation and scaling argument, the bound "kernel dimension at most one", and silent sources for **nonconvex** tanks, also with Morse-Smale dynamics. It leaves the sign for positive curvature open. The text of proposal #14158 (not the note) reports a numerical search of 360 deformations that passed sampled curvature tests, without a negative sign.
- New: the first tank of positive curvature with $`\operatorname{Re}K\lt 0`$, a rigorous certificate for it, an error bound that needs no estimate of the energy of $`D`$ (Lemma 7), the resulting exact silent source, and the proof that this convex tank is Morse-Smale.

## Scope and what stays open

- The question as stated is settled. No hypothesis is added.
- The example is extreme. The legs are tilted by about $`7\cdot10^{-13}`$ radians, and the ratio of the largest to the smallest radius of curvature is about $`2\cdot10^{23}`$. In floating point (not certified) a less extreme six-bump tank with smallest offset $`10^{-8}`$ has $`\operatorname{Re}K\approx-0.0122`$. Short searches with offsets $`10^{-7}`$ and larger found only positive values. A quantitative bound on the curvature ratio that would exclude silent sources is open.
- Convex silent tanks with Diophantine rotation number (the setting of arXiv 2301.12365) are not treated.
