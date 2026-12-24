# Kramers turnover: the Mel'nikov-Meshkov escape time as a theorem

**Result.** For the underdamped Langevin equation $`dq=p\,dt`$, $`dp=(-U'(q)-\gamma p)dt+\sqrt{2\gamma\epsilon}\,dB`$ in a single well with a nondegenerate barrier we prove, under exactly the hypotheses of the question, that

```math
e^{-\Delta U/\epsilon}\,E_{(q_m,0)}[\tau^\epsilon_\eta]\to\frac{2\pi}{\omega_0A(\delta)}\qquad\text{when }\epsilon\to0,\ \gamma(\epsilon)I(E_b)/\epsilon\to\delta\in(0,\infty).
```

The mean is finite for small $`\epsilon`$. This is the whole Task. The other two milestones of the question are proved as well: Kramers' low-friction law for every $`\gamma(\epsilon)`$ with $`\gamma/\epsilon\to0`$, at any rate, and the symmetric double well with the factor $`A(2\delta)/A(\delta)^2`$.

The formula is not new. It is due to Mel'nikov and Meshkov (1986). New is the proof of the limit.

## Claims

1. **Theorem A (the Task).** For every admissible $`U`$, $`\eta`$, $`\delta\in(0,\infty)`$ and $`\gamma(\cdot)`$ with $`\gamma I(E_b)/\epsilon\to\delta`$, the mean exit time from $`(q_m,0)`$ is finite for small $`\epsilon`$ and has the limit above.
2. **Proposition 2 (exact trapping identity).** At every $`\epsilon`$ and for almost every exit level $`y`$: (flux of entries through $`q=y`$ that are captured by a set $`B`$ at the bottom) times (mean exit time from the capture law on $`\partial B`$) = $`\int h\,e^{-H/\epsilon}dq\,dp`$, where $`h`$ is the probability to hit $`B`$ before leaving. A weighted form holds too. The identity is of a known type, the Hill relation. Lelièvre, Ramil and Reygner (arXiv:2206.13264, Theorem 2.12) prove it for Langevin dynamics, and Lee, Ramil and Seo (arXiv:2503.12610, Propositions 2.8 and 2.9) have a related identity with a capacity. Only the trapping form with the explicit flux is used here, and it is proved in full.
3. **Theorem B (Kramers' low-friction law).** If $`\gamma/\epsilon\to0`$ at any rate, then $`\frac{\gamma}{\epsilon}e^{-\Delta U/\epsilon}E_{(q_m,0)}[\tau^\epsilon_\eta]\to\frac{2\pi}{\omega_0I(E_b)}`$.
4. **Theorem C (symmetric double well).** The mean time from $`(-q_m,0)`$ to a fixed small ball around $`(q_m,0)`$, times $`e^{-\Delta U/\epsilon}`$, tends to $`\frac{2\pi}{\omega_0}\frac{A(2\delta)}{A(\delta)^2}`$.
5. **Lemma 11 (random walk).** For the walk with $`N(-\delta,2\delta)`$ steps and $`N_+`$ visits to $`(0,\infty)`$ after time 0, $`\int_0^\infty e^{-x}E_x[0^{N_+}]dx=A(\delta)`$ and $`\int_0^\infty e^{-x}E_x[(-1)^{N_+}]dx=A(\delta)^2/A(2\delta)`$.
6. **Uniform estimates (Lemmas 3 to 6).** No return from depth, an outer estimate, and a mean time at most $`C(1+\hat H)/(\gamma\epsilon)`$ to reach the bottom or to exit. The constants do not depend on a lower bound for the friction.

All claims are proved in `proof.md`.

## Idea of the proof

- Time reversal and the area formula give the exact identity of Claim 2. The mean exit time is then a Gibbs integral divided by a flux of captured entries.
- In units of $`\epsilon`$ the energy is exactly $`x_t=x_0+\gamma t+Y(\vartheta_t)`$, where $`Y`$ is a Brownian motion with drift $`-\frac12`$ and $`\vartheta_t=2g\int p^2dt`$, $`g=\gamma/\epsilon`$. On a monotone piece of the path $`\int p^2dt=\int|p|dq`$ is an area. One loop adds $`N(-\delta,2\delta)`$.
- Near the saddle $`\int p^2dt\le Cr^2`$ in a region of radius $`r`$, whatever the transit time is. So the sign of $`x`$ decides between crossing and return. The logarithmic transit time and the divergent thermal gain of perturbation theory do not matter.
- The limiting walk is solved by a Wiener-Hopf argument.

## Reproduce

`python3 -I verify.py` (one core, a few minutes, numpy, scipy, sympy). The output is in `check_output.txt`. The program does not replace the proof. It checks the generator computations symbolically, the Lyapunov inequality of Lemma 5 on samples with explicit constants in two potentials (cubic well and quartic double well), the walk constants to $`10^{-7}`$ or better, and the identities and limits by simulation. Each block has a negative control. The simulated values must agree with the formula within four standard errors, with no extra allowance. When the start level is far beyond the barrier, the time step shifts the start energy noticeably. The correction for this is computed from the integration scheme and is not fitted. Claim 1 uses the start level 0.1 beyond the barrier, where the shift is negligible, and three of its four runs have no correction. `src/convergence.py` makes the convergence study in `runs/convergence.log`.

## What stays open

Rates of convergence. The proof names every error term and shows that it vanishes (`proof.md`, Section 8), but the final convergence is qualitative and no rate is given. Also open are degenerate saddles or minima, more than one degree of freedom, and the intermediate regime $`\gamma\to0`$, $`\gamma/\epsilon\to\infty`$. We do not treat these.

## Closest earlier result

Lee, Ramil and Seo, arXiv:2503.12610, Theorem 2.6, prove the Eyring-Kramers law for the underdamped process at fixed friction. This is formally the end $`\delta=\infty`$. Avelin and Font (Hexagon preprint 2612.02911v2, unrefereed) prove a geometric version for locally Lipschitz potentials. According to the problem statement it is also at fixed friction. The formula with $`A(\delta)`$ was known from physics (Mel'nikov and Meshkov 1986, see arXiv:1304.1933, Section I and Eq. (4.16)). We found no earlier proof of any of the three limits.
