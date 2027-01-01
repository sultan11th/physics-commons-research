# PC-5288: higher response moments survive at finite density

**Answer: No.** In the infinite-dimensional theory of athermal active hard spheres with infinite persistence, the moments $`\chi_n`$ with $`n\ge2`$ do not vanish in the hard-wall limit. This is proved for purely repulsive hard spheres, at every density where a stationary non-arrested regime exists and its friction correction $`\chi_1`$ stays bounded in the hard-wall limit.

**Two conditions to keep in mind.** The existence of such a regime is the premise of the question. It is not proved here, so the theorem may be empty at a given density. Bounded $`\chi_1`$ is an assumption of ours. If $`\chi_1\to\infty`$, the velocity variance of claim 4 tends to zero, which means arrest in the hard-wall limit. That case stays open.

**Theorem.** Take purely repulsive spheres ($`w_0=0`$), a scaled density $`\hat\varphi\gt 0`$ and a bound $`X`$ on the friction correction. There are $`r\gt 0`$, $`c\gt 0`$ and $`\lambda_0`$ such that every stationary, non-arrested solution of the DMFT equations with $`\lambda\ge\lambda_0`$ and $`\chi_1\le X`$ has $`\int_r^\infty\tau M_R(\tau)d\tau\ge c`$. So $`\liminf_{t\to\infty}\chi_n(t)\ge c\,r^{n-1}`$ for every $`n\ge2`$, uniformly in $`\lambda\ge\lambda_0`$.

This is the opposite of the conjecture in arXiv:2108.02407, last sentence of Appendix B.4.1: "However, given that its validity is provided by the hard-wall limit of the interactions yielding a vanishing relaxation time of the response kernels, we conjecture that the same argument is valid at any density."

**Why.** The response of a pair relaxes fast only while the pair is in contact. After the pair leaves the wall $`V''=0`$, and the response is carried unchanged to the next hit. If all memory were instantaneous, each second hit would release the weight $`\zeta+\chi_1`$ at a lag of order one. Second hits occur because the collisional noise $`M_C`$ cannot be frozen in time. At first order in density the force on a pair only increases, there is one collision, and the effect is absent.

## Claims

1. The theorem above. Proved in `proof.md` (Sections 1 to 8). `verify.py` checks with exact rational intervals the numbers of the explicit contact, flight and second-contact path used there.
2. If the memory were local, a second hit would release exactly $`\zeta+\chi_1`$. Proved in Section 8, tested numerically on that path.
3. Stability of the gap process in the hard-wall limit and two-sided convexity bounds for its response (Lemmas 7 and 8). Proved, and tested on random paths and kernels.
4. Exact identities at every finite $`\lambda`$: $`\kappa=\int M_R`$ in the stationary state, and the stationary velocity variance of the relative free motion is $`v_0^2/(\zeta(\zeta+\chi_1))`$, so $`M_C(0)\le v_0^2\chi_1/\zeta`$. Proved (Lemma 2, Proposition 6). The balances behind them are tested by quadrature and by Monte Carlo.
5. Illustration, Monte Carlo and not part of the proof: a self-consistent stationary solution at $`\hat\varphi=1`$.

## Numbers for claim 5 (units $`\zeta=v_0=1`$, standard errors in brackets)

| $`\hat\varphi`$ | $`\lambda`$ | $`\chi_1`$ | $`\chi_2`$ | $`\chi_3`$ | $`M_C(0)`$ | $`\int_{1/4}^\infty M_R`$ |
|---|---|---|---|---|---|---|
| 0.5 | 200 | 0.1418 (0.0001) | 0.0029 (0.0001) | 0.0004 (<0.0001) | 0.1417 (0.0002) | 0.0029 (0.0001) |
| 0.5 | 800 | 0.1424 (0.0002) | 0.0014 (<0.0001) | 0.0003 (<0.0001) | 0.1427 (0.0003) | 0.0031 (0.0003) |
| 1 | 50 | 0.3212 (0.0003) | 0.0296 (0.0003) | 0.0098 (0.0004) | 0.3174 (0.0005) | 0.0416 (0.0006) |
| 1 | 100 | 0.3261 (0.0003) | 0.0208 (0.0003) | 0.0086 (0.0003) | 0.3232 (0.0005) | 0.0253 (0.0005) |
| 1 | 200 | 0.3289 (0.0003) | 0.0155 (0.0002) | 0.0083 (0.0006) | 0.3277 (0.0004) | 0.0240 (0.0004) |
| 1 | 400 | 0.3313 (0.0003) | 0.0139 (0.0005) | 0.0098 (0.0012) | 0.3290 (0.0004) | 0.0251 (0.0006) |
| 1 | 800 | 0.3326 (0.0014) | 0.0112 (0.0005) | 0.0071 (0.0003) | 0.3304 (0.0005) | 0.0247 (0.0014) |
| 2 | 50 | 0.9049 (0.0019) | 0.2173 (0.0018) | 0.2172 (0.0044) | 0.8561 (0.0029) | 0.4024 (0.0019) |
| 2 | 200 | 0.9562 (0.0036) | 0.1790 (0.0059) | 0.2510 (0.0144) | 0.9135 (0.0016) | 0.2018 (0.0035) |

At $`\hat\varphi=1`$ the mass of the response above lag 1/4 (last column) shows no significant decrease from $`\lambda=100`$ to $`800`$. Over the same range $`\chi_2`$ falls by about a factor 2, while $`1/\lambda`$ falls by a factor 8. Without the force noise $`\chi_2`$ falls as $`1/\lambda`$ (0.0049 at $`\lambda=100`$, 0.0025 at $`\lambda=200`$). The time step is 0.004 for $`\lambda\le100`$, 0.002 for $`\lambda=200`$ and $`400`$ and 0.001 for $`\lambda=800`$. The time window is 8. No extrapolated hard-wall value is claimed. The errors are the scatter over six damped sweeps. The sweeps are correlated, so these errors are rough, and they do not include the errors from the time step and the window. At $`\hat\varphi=2`$ the window error is visible: the velocity variance times $`1+\chi_1`$, which is exactly 1 by claim 4, comes out as 1.005 and 1.012. With windows 16 and 24 and 20 sweeps at $`\lambda=50`$ it returns to 1 within about 0.002 (logs `runs/window_*`), with $`\chi_2`$ near 0.23.

In the row $`\hat\varphi=0.5`$, $`\lambda=800`$ the value of $`M_C(0)`$ lies above $`\chi_1`$ by 0.0003, although claim 4 gives $`M_C(0)\le\chi_1`$ in these units. The excess is about one combined standard error. It is noise and does not contradict the exact inequality.

The product $`\lambda\,dt`$ runs from 0.2 to 0.8 in the table, so the contact layer is only coarsely resolved. Five runs with another time step show the size of this error (logs `runs/step_*`, compared with the table rows marked with a star).

| $`\hat\varphi`$ | $`\lambda`$ | $`dt`$ | $`\chi_1`$ | $`\chi_2`$ | $`M_C(0)`$ | $`\int_{1/4}^\infty M_R`$ |
|---|---|---|---|---|---|---|
| 0.5 | 200 | 0.004 | 0.1417 (0.0001) | 0.0033 (0.0001) | 0.1414 (0.0002) | 0.0033 (0.0002) |
| 0.5 | 200 | 0.002* | 0.1418 (0.0001) | 0.0029 (0.0001) | 0.1417 (0.0002) | 0.0029 (0.0001) |
| 0.5 | 200 | 0.001 | 0.1419 (0.0001) | 0.0027 (0.0001) | 0.1420 (0.0003) | 0.0033 (0.0002) |
| 0.5 | 800 | 0.002 | 0.1427 (0.0002) | 0.0018 (0.0001) | 0.1425 (0.0002) | 0.0032 (0.0002) |
| 0.5 | 800 | 0.001* | 0.1424 (0.0002) | 0.0014 (<0.0001) | 0.1427 (0.0003) | 0.0031 (0.0003) |
| 1 | 100 | 0.004* | 0.3261 (0.0003) | 0.0208 (0.0003) | 0.3232 (0.0005) | 0.0253 (0.0005) |
| 1 | 100 | 0.002 | 0.3264 (0.0002) | 0.0204 (0.0003) | 0.3242 (0.0006) | 0.0254 (0.0004) |
| 1 | 800 | 0.001* | 0.3326 (0.0014) | 0.0112 (0.0005) | 0.3304 (0.0005) | 0.0247 (0.0014) |
| 1 | 800 | 0.0005 | 0.3317 (0.0009) | 0.0102 (0.0008) | 0.3306 (0.0009) | 0.0228 (0.0017) |

A coarse step makes $`\chi_2`$ too large, by more than the printed errors at $`\hat\varphi=0.5`$. At $`\hat\varphi=0.5`$, $`\lambda=800`$ halving the step lowers $`\chi_2`$ by about a quarter, and the remaining error of that row is not known. The values of $`\chi_2`$ at the largest $`\lambda`$ are therefore not converged, and the table alone does not show that $`\chi_2`$ has a positive limit. That statement rests on the proof. The changes in $`\chi_1`$, $`M_C(0)`$ and the response mass above lag 1/4 are within about two standard errors.

## Reproduce

`python3 -I verify.py` from inside this folder (numpy, one core, about 40 seconds). It prints one line per claim and exits 0 only if all pass. The output is in `check_output.txt`. The solver for the table is `src/gap.c` with the driver `src/scf.py`, and `src/table.py` summarizes the logs in `runs/` (means and errors over sweeps 4 to 9).

## Hypotheses and what stays open

- Assumed, as in the question: a stationary regime without arrest exists. The precise form is (R1) to (R3) in `proof.md`.
- Assumed in addition: $`\chi_1`$ stays bounded as $`\lambda\to\infty`$. The case $`\chi_1\to\infty`$ (arrest in the hard-wall limit) is open.
- The starting point is the DMFT system (23) to (30) of arXiv:2108.02407. Its derivation from particles is not part of the proof.
- The sticky case $`w_0\gt 0`$ is not treated. One family of potentials is enough for the answer No.
- The constants $`r`$ and $`c`$ are not explicit. The exact hard-wall value of $`\chi_2`$ at a given density stays open.

## Closest earlier results

- arXiv:2002.09216, Section III.2: for equilibrium Newtonian hard spheres the memory function has a regular part that counts later returns to the wall. The idea that returns produce regular memory is due to that paper. There the motion has a thermal bath, one memory function is enough, and nothing is said about the moments $`\chi_n`$.
- arXiv:2108.02407: the first order in density, where $`\chi_n\to0`$ for $`n\ge2`$, and the conjecture quoted above.
- Known mathematics behind Lemmas 7 and 8: the directional derivative of the one-dimensional Skorokhod reflection map (Mandelbaum and Massey 1995, reviewed in arXiv:1602.01860, Section 6). It is constant in flight and is reset at the wall. The lemmas carry this rule over to regularized walls with a nonlocal memory kernel.
- New here: the answer for the athermal active case, the proof that self-consistency forces second hits, the result for all $`n\ge2`$ at once and at every density where the hypotheses hold, and the identities of claim 4 at finite $`\lambda`$.
