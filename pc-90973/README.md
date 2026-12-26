# Spherical diffusion encoding pays an unavoidable inverse-order penalty

**Answer to the question: yes.** With $`N=n+2`$, $`\liminf_{n\to\infty}N(1-S_n/F_n)\gt 0`$. Equivalently $`F_n-S_n\ge c/N^3`$ for some $`c\gt 0`$ and all large $`n`$. The full proof is in `proof.md`.

## Claims

1. For every $`n\ge0`$ the free optimum $`F_n`$ equals the value of its convex relaxation, and every free maximiser stays in a fixed plane.
2. For every $`n\ge0`$, $`F_n-S_n\ge S_n^4/(144F_n)`$. So $`S_n\lt F_n`$ at every order.
3. Surgery and commutator identities. If $`u`$ is a scalar waveform with $`\int u/(t-\zeta_0)\,dt=0`$, multiplying it by the real and imaginary parts of $`\mathcal B=(t-\zeta_0)/(t-\bar\zeta_0)`$ keeps all moments at zero, keeps the sum of squares, and changes the energy only by $`O(N^{-4})`$.
4. (Main result) $`\liminf N(1-S_n/F_n)\gt 0`$. The same holds for all waveforms with $`\lambda_{\min}(B)\ge\beta\operatorname{tr}B`$, for each fixed $`\beta\gt 0`$.
5. Compactness lemma. If the loss of a waveform is within $`O(1/N)`$ of the common two-term law, its slow part divided by an explicit scalar outer function has bounded weighted Dirichlet energy. A planar waveform attains that law.

## Idea of the proof

Let $`\lambda`$ be the multiplier of the free problem. The quadratic form $`R(g)=\int\lambda g^2-\int(\int_0^tg)^2`$ is nonnegative on scalar waveforms with vanishing moments. If a spherical waveform were within $`o(N^{-3})`$ of $`F_n`$, every projection of it would nearly annihilate $`R`$. In three dimensions some projection always vanishes at a chosen complex point (two real equations, three unknowns). Such a projection can be multiplied by phase factors without breaking the moments. An antisymmetric combination then removes the unknown $`\lambda`$ completely and leaves an explicit integral of size $`N^{-3}`$ that would have to vanish. This forces the local plane of the waveform to be constant, which contradicts a spherical tensor.

## Reproduce

`python3 -I verify.py` (numpy and scipy, a few seconds). It prints one line per claim and includes negative controls. Output is in `check_output.txt`. The polynomial identities are checked in exact rational arithmetic. Items marked (float) are numerical tests of lemmas that are proved in `proof.md`. The asymptotic statement itself, and every statement for all $`n`$, rests on the written proof and not on a computation.

`src/fixedpoint.py` (for example `python3 -I src/fixedpoint.py 14 3`, order and number of random starts) is an ascent for the free problem with a test of its multiplier. Its results for $`n=14,18,28,38`$ are in `runs/`. They are floating point evidence only: with three free axes the ascent always ended in a plane, and the discretised dual values give scaled gaps $`N(1-S_n/F_n)`$ of about 1.27, 1.32, 1.41 and 1.46. These numbers are approximations and not rigorous bounds.

## What stays open

The value of the lower limit is not computed, and no explicit $`c`$ or threshold order is given, because the last step uses compactness. The explicit bound in claim 2 is of size $`N^{-6}`$.

## Relation to earlier work

The closest earlier result is the proposal of this problem (Zhang and Cui, repository `DelicateNorman/spherical-encoding`, commit 0ca7a8f5). It proves the common law $`\frac{2}{3N^2}(1-\frac{3\log N}{8N}+O(1/N))`$ for both optima and $`S_n\lt F_n`$ for $`n\le8`$, and says that the sign of the lower limit is not known. Our proof reuses its frequency gap, energy formula, loss splitting and logarithmic carrier, with proofs repeated. New here are the planarity and exact relaxation at every order, the explicit gap at every order, the surgery and commutator identities, the Green remainder with the compactness lemma, and the positive lower limit. Convex duality for quadratic problems of this type is standard.
