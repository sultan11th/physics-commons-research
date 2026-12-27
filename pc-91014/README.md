# PC-91014: the answer is no, for every pair of coefficients

**Result.** Fix any $`\nu,\kappa\gt 0`$. For every $`K`$ and every small $`\delta\gt 0`$ there are smooth, compactly supported data with $`\theta_0=0`$ and $`E(0)=\delta`$ whose solution reaches
$`E(t)\ge K\delta`$ at a time $`t\le C_K\delta^{-4}`$. So no constants $`C,\delta_0`$ with $`\sup_tE(t)\le C\delta`$ exist on $`\mathbb R^2`$. The same holds without temperature, for the Navier-Stokes equations with viscosity in one direction.

## Claims
1. **Amplification beyond every factor (Theorem 1).** As stated above, for every $`\nu,\kappa\gt 0`$. The growth happens inside the lifetime of the unique smooth solution, and any strong solution of the stated class coincides with it.
2. **Long-wave limit (Lemmas 3 and 4).** If the factor $`K`$ is never exceeded, the rescaled flows converge to a solution of $`U_s+UU_X+VU_Y=\varepsilon U_{XX}`$, $`U_X+V_Y=0`$, without pressure, with $`U\ge0`$, mass at most the initial mass, and $`\|U_{YY}\|\le K_1`$, where $`\varepsilon=\nu/M`$ and $`K_1\le2K`$.
3. **Convexity inequality (Lemma 5).** For $`F`$ a smoothed positive part, $`\iint[F((\sigma+s)U-X)-F(-X)]`$ grows at most by the time integral of the mass in $`X\lt 0`$ plus $`6\varepsilon\eta^{-2}m(\sigma+1/2)`$.
4. **Curvature bound (Lemmas 6 and 7).** On the axis the limit flow is a Burgers fan, and for $`\varepsilon\le1600^{-3}`$ every such solution has $`K_1\ge3.4\cdot10^{-6}\varepsilon^{-1/12}`$. As $`\varepsilon\to0`$ this contradicts any fixed $`K`$.
5. **No temperature (Theorem 2).** Claim 1 holds for $`u_t+u\cdot\nabla u+\nabla p=\nu\partial_x^2u`$ on $`\mathbb R^2`$.

All five claims are proved in `proof.md`. The proof is new and has not been read by a specialist in partial differential equations. Such a reading is advisable before the result is relied on.

## Reproduce
`python3 -I verify.py` (numpy, scipy, sympy, mpmath, one core, under two minutes). It checks the exact identities and constants of the proof, and runs consistency tests on simulations of the limit equation and of the full system. A line `CLAIM n: PASS` means that these checks passed. It does not verify unbounded amplification by computation. The theorems rest on `proof.md`. The program contains negative controls. Its
output is in `check_output.txt`. The simulations are illustrations and tests. They are not part of the proof, and their data are not small. The largest gain seen in them is 1.999 (`runs/full_system.txt`, made with `src/extra_runs.py`).

## Closest earlier results
- The partial result in the problem entry (Zhang and Cui, 26 December 2026) gives the time to gain a small fixed factor $`1+\beta`$, of order $`\beta\delta^{-4}`$. It says that it does not give arbitrarily large gain. New here: every factor $`K`$, on the same time scale.
- Adhikari, Ben Said, Pandey and Wu (2022) prove stability on $`\mathbb T\times\mathbb R`$ and state that the problem on $`\mathbb R^2`$ "remains an open problem", with and without temperature. The answer on $`\mathbb R^2`$ is new here and is the opposite of the answer on $`\mathbb T\times\mathbb R`$.
- arXiv 2611.23937 proves stability on $`\mathbb R^2`$ for viscosity in one direction and no temperature, for reflection-symmetric data with a small weighted norm. Claim 5 shows that such extra assumptions cannot all be dropped.

## What stays open
Nothing of the stated question. It is not decided whether all small $`H^2`$ data have a global strong solution. The question does not need this, because the answer is no in either case. Also not addressed: the best growth rate in $`K`$, explicit $`\delta_K`$, whether $`E`$ can be unbounded for one fixed datum, and which extra norms of the data restore uniform stability.
