# The lifetime constant of the parabolic magnetic bottle

**Result.** The conjectured formula is true. For the full focused-transport process in $`B=1+(x/h)^2`$, $`h=\log m/(2\pi m)`$, killed at $`|x|=h\sqrt{m-1}`$,

```math
\tau_m=2\log m-\log\log m+2\gamma-2+\frac{2-\pi^2/6}{\log m}+O\Big(\frac{\log\log m}{(\log m)^2}\Big).
```

This proves $`\tau_m=2\log m-\log\log m+2\gamma-2+o(1)`$, and it gives the next term. No averaging is assumed. Testing for loss once per half bounce predicts the correct constant, although the mirror force acts continuously.

Write $`H_m=2\log m-\log\log m+2\gamma`$ and $`y=\sqrt{(1-\mu^2)/B(x)}`$.

## Claims

1. **Exact identities.** With $`X=x/h`$ and $`\Theta=-h\arctan(X\mu/(1+yB))`$, the generator satisfies $`\mathcal L(2\log y)=-1`$, $`\mathcal L(1/y)=1/(2By^3)`$, and streaming gives $`\mathcal D\Theta=y-1/B`$. The scattering clock $`\int dt/B`$ per half bounce of a free orbit is $`\pi h`$ for every orbit. (Proved in Section 1, checked symbolically.)
2. **Outer leg.** Explicit super- and subsolutions give the exponential moments of the passage from $`y=y_3`$ to $`y=y_2`$. The averaged eigenfunction is proportional to $`2\log y+1/\lambda+2-4\lambda+O(\lambda^2)`$. (Proved in Section 2, inequalities tested at random points.)
3. **Planar problem.** A planar Brownian motion tested once per clock $`\pi h`$ in a disc of radius $`m^{-1/2}`$ has the constant $`H_m-\pi^2/(6\log m)+O((\log m)^{-2})`$, uniformly in the phase of the next test. (Proved in Section 3, checked by a linear integral equation and a random walk.) The constant itself was known, see below.
4. **Comparison for the full process.** Up to an error $`m^{-10}`$, the loss probability of an inner leg of the full bottle lies between those of the planar problem with disc radii $`m^{-1/2}(1\pm m^{-1/5})`$. (Proved in Section 4, tested by simulation of the full bottle.)
5. **Theorem 1.** The formula above. The uniform exponential moment is finite at $`s=1/(H_m-2+\epsilon)`$ and infinite at $`s=1/(H_m-2-\epsilon)`$ for each fixed $`\epsilon\gt 0`$ and all large $`m`$. (Proved in Section 5. The program checks the balance of the two constants, not the lifetime itself.)
6. **Theorem 2.** The mean exit time is $`H_m+2\log y-\pi^2/(6\log m)+O((\log m)^{-2})`$, uniformly for starts with $`y\ge\sqrt{\pi h}\,(\log m)^2`$. From $`x=\mu=0`$ it exceeds the lifetime by $`2+o(1)`$. (Proved in Section 5. The program checks its two ingredients, the exact passage mean $`2\log(y_0/a)`$ in the simulated bottle and the renewal sum.)

## How to reproduce

`python3 -I verify.py` from this folder. It needs numpy, sympy and mpmath, uses one core, and prints one line per claim. The saved output is `check_output.txt`.
A PASS of claims 2 to 6 is a numerical test of the statement printed on its line. No PASS uses a heuristic allowance. The asymptotic statements rest on `proof.md`. Lines after `ILLUSTRATION` are comparisons at moderate $`m`$ and no claim depends on them. The program contains negative controls: altered identities, wrong constants and a simulation with halved scattering must all be rejected.

`src/bottle_mc.cpp` and `src/inner_mc.cpp` are the simulation programs. Their raw output is in `runs/`.

## What the simulations show

- Inner cycles of the full bottle (starts at $`5\sqrt{\pi h}`$, stops at $`15\sqrt{\pi h}`$): the measured constant minus $`H_m-\pi^2/(6\log m)`$ is $`-0.030\pm0.050`$ and $`-0.056\pm0.035`$ at $`m=10^6`$ (two step sizes) and $`-0.026\pm0.059`$ at $`m=10^8`$. The box constant would differ by $`2\log2`$.
- Passage means of the full bottle at $`m=100`$ and $`1000`$ agree with the exact value $`2\log(y_0/a)`$ within two standard errors.
- Illustration only: the simulated lifetime is $`15.480\pm0.040`$ at $`m=10^4`$, where the balance of the two constants gives $`15.460`$. At $`m=10^3`$ it is $`11.080\pm0.024`$ against $`11.203`$, a gap of five standard errors. We attribute it to finite $`m`$ but have not derived a correction.
- Illustration only: means from $`y`$ uniform on $`(0,1)`$ are $`10.700\pm0.019`$ against $`10.799`$ at $`m=10^3`$ and $`15.206\pm0.033`$ against $`15.176`$ at $`m=10^4`$. Theorem 2 does not apply there, because its level $`\sqrt{\pi h}\,(\log m)^2`$ exceeds $`1`$.

**Range of the proof.** The threshold $`m_0`$ is astronomically large for the proof as written. One of its estimates (Lemma 9, item 3) takes effect only from about $`\log m=2142`$, that is $`m\approx10^{930}`$. This comes from generous powers of $`\log m`$ chosen for a short proof. All simulations here have $`m\le10^8`$. They illustrate the mechanism and the constants, and they do not test the theorem in its range.

## Closest earlier results

- The note of the proposers (X. Zhang and Z. Cui, December 2026) proves $`\tau_m\ge\frac32\log m-2+o(1)`$ for the full process. It proves $`H_m-2+o(1)`$ for an orbit-averaged model and $`H_m+2\log2-2+o(1)`$ for a uniform box. It names the missing step: return estimates near the small target for the joint process. Section 4 supplies this step.
- Qiu Rui (December 2026 preprint, periodic problem (9a), the paragraph after it, and Appendix E.1) has the planar constant and its $`-\pi^2/(6\log m)`$ correction for a square-well mirror. That paper has no lifetime constant and no continuous mirror force. We do not claim the planar constant as new.

New here: the comparison theorem for the full parabolic process, the proof of the lifetime formula, its $`1/\log m`$ term, and the mean exit time.

## What stays open

The constants in the error terms and $`m_0`$ are not computed, so no bound is claimed for a given finite $`m`$. A proof with a moderate $`m_0`$ is open. Other field profiles and other scalings of $`h`$ are not treated.
