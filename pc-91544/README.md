# Diffusion on a slowly moving disordered chain: $`D/\Omega\to\infty`$ is proved for every $`W`$

**Result.** One particle on $`\mathbb Z`$ with hopping 1 and on-site energies $`Wg_x(\Omega t)`$, where the $`g_x`$ are independent stationary damped oscillators driven by white noise. For every $`W\gt 0`$ there are $`C`$ and $`\Omega_0\gt 0`$ (both depend on $`W`$) such that for $`0\lt \Omega\le\Omega_0`$

```math
D^-(\Omega,W)\ \ge\ \Omega\,\ln\tfrac1\Omega\,\exp\Big(-C\sqrt{\ln\ln\tfrac1\Omega}\Big).
```

So $`\lim_{\Omega\to0+}D^-(\Omega,W)/\Omega=\infty`$ for every $`W\gt 0`$. The statement of the task is **proved**. The limit $`\eta\to0`$ is taken first, on the infinite chain, with the stated noise and without an assumed loss of phase.

## Claims

1. **Variational bound (Proposition 1).** For every nice test operator $`f`$ such that $`G_af`$ has no part of degree 0 in $`p`$, $`D^-\ge(\mathrm{Re}\langle J,f\rangle)^2/Q(f)`$.
2. **Exact constraint (Lemmas 2 and 3).** A small residual at degree 0 can be removed exactly. Its mean vanishes by parity and the rest is a Gaussian divergence.
3. **Spectral bounds (Lemmas 4 and 5).** If at most two sites $`A`$, $`A+d`$ of a box are high, the top gap is at least $`\frac23(2W\ell+3W+2)^{-(d-1)}`$, and the top state and the squared reduced resolvent decay exponentially.
4. **Flow profiles (Lemma 6).** Explicit one-dimensional flows move the high site, with explicit norm bounds.
5. **Test operator (Section 6).** A stationary current of the top state has gain at least $`\Omega\sum_d(d-\frac13)`$, and its residual at degree 0 is a pure boundary term.
6. **Theorem.** The bound above, with the explicit form $`D^-\ge\Omega\,r^3\gamma(\ell)^2/(738M^2)`$ of (8.3) and (8.4).

All six are proved in `proof.md`. `verify.py` tests the ingredients. It does not replace the proof. In particular the limit $`\Omega\to0`$ rests on the written proof only.

## What the program tests

| Claim | Test | Arithmetic |
|---|---|---|
| 1 | $`D_\eta`$ simulated from its definition against the resolvent, and the bound for 300 random and 3 optimized test operators, period-2 potential | floating point |
| 2 | level formulas, divergence equation, norm bounds, parity | exact rational |
| 3 | gap bound in 120 configurations (Sturm counts), decay bounds in a part of them, derivative bounds (4.2) in 150 others | exact rational for the gap, 40 digits for the decay, floating point for the derivatives |
| 4 | divergence identities and norm bounds at 5 parameter pairs, constants of the bump function | quadrature with 25 digits, intervals only for the bump constants |
| 5 | commutator identity, gain, and the full residual formula (6.4), small boxes | floating point |
| 6 | the explicit leading bound and inequality (8.4) at sampled values | 50 digits |

Each claim has a negative control or a wrong-sign test that must fail.

## Reproduce

`python3 -I verify.py` (about half a minute on one core, needs numpy, scipy and mpmath). `python3 -I verify.py 3 5` runs selected claims. The saved output is `check_output.txt`.

## Closest earlier results, and what is new

- Borgonovi and Shepelyansky, Phys. Rev. E 51, 1026 (1995), report $`D\propto\omega^{2/3}`$ from a heuristic argument and numerics. The divergence is therefore a known physics prediction. New here is a proof.
- Paul and Amir, arXiv:1812.04166, study the same Hamiltonian with damped-oscillator noise. Their approximate formula (nearest-neighbour Landau-Zener crossings) tends to $`c/(\pi\tau)`$ for slow noise, so $`D\tau`$ would stay bounded. The Corollary in Section 9 covers their noise and shows $`D\tau\to\infty`$.
- Fröhlich and Schenker, arXiv:1506.01921, Section IV, prove bounds linear in the noise strength when the disorder is static and the noise is separate. When the disorder itself moves, the linear upper bound fails.
- Tcheremchantsev, Commun. Math. Phys. 196, 105 (1998), mp_arc 97-570, proves two-sided bounds $`0\lt C_1\le D(z)\le C_2`$ on the averaged diffusion constant in $`d=1`$ for Markov potentials. This is the earlier rigorous lower bound on $`D`$ in this family. It assumes a self-adjoint generator with discrete spectrum and a bounded potential, and it does not state how $`C_1`$ depends on the rate.
- The variational bound is of a standard kind, see Eq. (25) of Dhar, Venkateshan and Lebowitz, arXiv:1009.3212, and the works of Bernardin and Sethuraman cited there. Lemma 1 proves the needed inequality directly for the present model. The current-carrying test operator and the lower bound that is superlinear in the rate were not found in the search.

## What stays open

- The true asymptotics. The Theorem does not decide between a power law such as $`\Omega^{2/3}`$ and $`\Omega`$ times a power of $`\ln(1/\Omega)`$. The bound is not claimed to be sharp.
- An upper bound on $`D^+`$.
- Milestone 2 of the problem: divergence of the spread within one lattice time, $`\mathbb E\sum_xx^2|\psi_{s/\Omega}(x)|^2`$ at fixed $`s`$. It is a separate statement, neither implied by the Task nor implying it, and it is not addressed here. Milestone 1 (some $`W`$, upper limit of $`D^+/\Omega`$ infinite) follows from the Theorem because $`D^+\ge D^-`$.
- The proof uses rare high sites, and its explicit bound exceeds $`\Omega`$ only at extremely small $`\Omega`$ ($`\ln R`$ from about 600 at $`W=4`$ to about 5700 at $`W=1/4`$, where $`R`$ is about $`2\ln(1/\Omega)`$). It says nothing about simulations at accessible rates.

Not read, because access was blocked: the theses of Tilocco (Michigan State, 2020) and Musselman (Michigan State, 2012), an article by Kassner (Z. Phys. B 70, 229, 1988), the full text of the 1995 article, and earlier work of M. Wilkinson on slowly varying disorder, which Shepelyansky's report page mentions as giving a different prediction (not identified). The search showed no sign of this theorem in them. They may affect the account of earlier predictions.
