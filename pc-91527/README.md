# Spin coherent states minimise the spherical Wigner negativity at spin 3

**Answer to the question: yes.** For every unit vector $`\psi\in\mathbb C^7`$

```math
\delta(\psi)\ \ge\ \delta(|3\rangle)+\tfrac{3}{20}\,(1-H(\psi)),\qquad H(\psi)=\max_{\mathbf n}|\langle3;\mathbf n|\psi\rangle|^2,
```

so $`\delta(\psi)\ge\delta(|3\rangle)`$, with equality only for spin coherent states. Here $`0.00311284218044\lt \delta(|3\rangle)\lt 0.00311284218045`$.
The constant $`3/20`$ cannot be replaced by $`0.1595`$.

The proof is computer-assisted. The written part is `proof.md`. The finite part is a certificate that `verify.py` checks with rigorous error bounds.

## Idea

1. For any region $`S`$ of directions, $`\delta(\psi)\ge-\int_SW_\psi\,d\mu`$, and the right side is a quadratic form in $`\psi`$.
2. Put the maximum of the Husimi function at the north pole. Then the coefficient of $`|2\rangle`$ vanishes, and the states form a bounded domain with nine real parameters.
3. Near the coherent state, shift the zeros of the Wigner function to first order and bound the remainder explicitly. This covers a small box.
4. Cover the rest by boxes. For each box one region $`S`$, adapted to the worst mixture of states in the box, gives a positive quadratic form. A few boxes are excluded because
   their Husimi maximum is not at the pole.

## Claims

1. $`W_{|3\rangle}`$ has exactly four zeros in $`x=\cos\theta`$, and $`\delta(|3\rangle)`$ lies in the interval above. Checked by interval arithmetic.
2. The inequality with constant $`3/20`$ holds in an explicit box around the coherent state (Lemma 4). The analysis is in `proof.md`, the final matrix inequality is checked by the program.
3. $`\delta(\psi)\ge\delta(|3\rangle)`$ for all states outside this box, by a certificate with 3183 nodes (`cert_c0.txt`). With claim 2 this answers the question.
4. The inequality with constant $`3/20`$ holds outside the box, by a certificate with 73373 nodes (`cert_c015.txt`). With claim 2 this gives the theorem.
5. For $`\psi\propto|3\rangle+|1\rangle/1000`$ the ratio $`(\delta(\psi)-\delta(|3\rangle))/(1-H(\psi))`$ is below $`0.1595`$.
6. Tests that are not part of the proof: the kernel against its definition, the region matrices against direct quadrature, leaf bounds against sampled values, the arithmetic against rational
   numbers, and six wrong inputs that must be rejected.

The passage from these checks to the statement for all states (normal form, Lemmas 1 to 7) is proved in `proof.md`.

## Reproduce

`python3 -I verify.py` runs in about 25 seconds on one core and needs numpy and mpmath. It does not use the search program. Its output is in `check_output.txt`.

The certificates come from `src/search.cpp`. To rebuild them, run
`g++ -O3 -march=native -ffast-math -pthread -o search src/search.cpp` and then `./search cert_c0.txt 0 12 200000` and `./search cert_c015.txt 0.15 12 200000` (under a minute each on 12 threads).
Rebuilding is not needed for the check. `src/random_test.py SEED COUNT` evaluates the inequality on random states in floating point, with separate code. Its output for three seeds is in `runs/`. These files are illustrations only and no part of the proof.

## Relation to earlier work

- Davis, Hennigar, Mann and Ghose (arXiv 2206.00195) state the conjecture and find the coherent state as the minimum numerically for spins up to 3 (Sec. V.3 for spin 3). They do not prove it.
- Closest earlier result: Blore (spin-wigner-stability, December 2026, unrefereed), Theorem B together with the certified list of 29 spins in the README.
  Theorem B is conditional: if all second-order coefficients are positive, coherent states are strict local minimisers up to rotation. The program output `results/stability_map.txt` certifies the condition at spin 3,
  with smallest coefficient in $`[0.159489,0.159490]`$. No size of the neighbourhood is given. PROOF.md says that "nothing is said about global minimisers", and the README lists the global question at these spins as open. The normal form with vanishing $`|2\rangle`$ coefficient and the second-order coefficients also appear there.
- Yang (November 2026, unrefereed) gives a positive lower bound for all pure states that is far below the coherent value.
- The problem proposal excludes states with small weight on $`|\pm3\rangle`$ along some axis, by a fixed band region.

New here: the global inequality for every pure state, the equality case, and the quantitative version with a constant that is optimal up to 7 percent.

## Open

Other spins are not treated. According to the Open Quantum Problems page F18, the global question is open at the other spins where the coherent states are local minimisers, except spin 1/2. The exact best constant, between $`0.15`$ and $`0.1595`$, is not determined.
