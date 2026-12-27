# Bulk moment constant of the Gaussian beta ensemble

**Result.** Given Theorem A of arXiv:2611.02205 (Fisher-Hartwig asymptotics on the circle, an unrefereed preprint of November 2026), for every beta > 0, every real gamma > 0 and every fixed z with 0 < |z| < 1, the ratio
E|Phi_N(z)|^gamma / ((N rho)^r m^(gamma c)) converges as N goes to infinity. The limit does not depend on z. It is

K_beta(gamma) = pi^(r - gamma/2) (4/pi)^(-gamma c) A_beta(gamma), with r = gamma^2/(2 beta) and c = 1/2 - 1/beta,

where A_beta(gamma) is the circular constant. Given that theorem, this answers the whole question. Both the existence of the limit and its value are proved here through it. The value was proposed before. It was proved for beta = 2 (Krasovsky, as cited in the sources) and for even powers (a theorem of Desrosiers and Liu, as proved in arXiv:2502.07142, Propositions 2.1 and 3.1, the original was not opened). New here is the proof for all real powers at all beta.

The proof uses three results of others: the independence theorem for circular Jacobi ensembles (arXiv:0804.4512, Theorem 3.2), the circular Fisher-Hartwig formula with two points (arXiv:2611.02205, Theorem A, an unrefereed preprint of November 2026), and the Gaussian moments of order 2 and 4 (arXiv:2502.07142, (1.16), as proved there in Propositions 2.1 and 3.1). All other steps are proved in `proof.md`.

## Claims

1. (Main theorem, proved in `proof.md`, Sections 2 to 6, given Theorem A of arXiv:2611.02205.) The limit exists, is independent of z and equals K_beta(gamma), for all beta > 0, gamma > 0, 0 < |z| < 1. The checker compares K with deterministic computations of non-even moments up to N = 400. This is numerical evidence only. The proof is on paper.
2. (Lemma 1.) The characteristic polynomial of every circular Jacobi ensemble comes from one real chain of independent 2x2 matrices that does not depend on the size. The checker confirms exact rational equality with the definition in 12 cases.
3. (Lemmas 5 and 6.) In the elliptic frame one step multiplies the averaged moment by 1 + gamma a + gamma^2 b, with a and b free of gamma, up to O(j^(-3/2)). Phase mode k is damped by k^2 v_j with v_j at least 3/(8 beta j sin^2 theta_j), up to O(j^(-3/2)). The checker tests this for j up to 10^7 and delta up to 10^9.
4. (Proposition 8, proved in `proof.md`.) Between size N and any larger size n the logarithm of the moment changes by A gamma + B gamma^2 + o(1), uniformly in n and in large delta. The checker tests the consequence for powers 6 and 1 at finite sizes. This is numerical evidence only. The proof is on paper.
5. (Section 6 and Proposition 9.) At gamma = 2p the constant A_beta equals the closed product (1.17) of arXiv:2502.07142. In general A_beta(gamma) = Gamma(1+gamma)/Gamma(1+gamma/2)^2 times G_a(1+gamma/2)^2/G_a(1+gamma) with a = 2/beta and G_a(u+1) = Gamma(1+a u) G_a(u). Formula (10) of Oberwolfach Report 24/2026, as we read it from the page image, gives 1/(2 pi) at beta = gamma = 2, where the true value is 1. A different convention for G in the report would change this remark. The theorem does not depend on it.

## Reproduce

`python3 -I verify.py` (one core, about 90 seconds, needs numpy and scipy). `python3 -I verify.py 2 5` runs selected claims. The saved output is `check_output.txt`.

`src/gbe_moment.py` computes E prod|z-x_j|^gamma for any real gamma from the tridiagonal model, without any step of the proof. Values of log(ratio/K) from `runs/`:

| beta | gamma | z | N=50 | N=100 | N=200 | N=400 | N=800 |
|---|---|---|---|---|---|---|---|
| 0.7 | 1.0 | 0.5 | 0.00774 | 0.00378 | 0.00186 | 0.00092 | 0.00046 |
| 1.4 | 2.5 | 0.8 | 0.12326 | 0.06057 | 0.03188 | 0.01519 | 0.00784 |
| 1.0 | 1.0 | 0.5 | 0.00423 | 0.00209 | 0.00105 | 0.00052 | 0.00026 |
| 1.0 | 3.0 | 0.5 | 0.20919 | 0.10671 | 0.05383 | 0.02705 | 0.01356 |
| 2.0 | 1.0 | 0.5 | -0.00099 | -0.00165 | 0.00105 | 0.00040 | -0.00007 |
| 3.0 | 1.5 | 0.3 | -0.02057 | 0.00933 | -0.00347 | -0.00151 | -0.00326 |
| 3.0 | 5.0 | 0.5 | 0.03908 | 0.05266 | 0.03336 | 0.02579 | 0.01491 |
| 4.0 | 1.0 | 0.15 | 0.00530 | -0.02449 | 0.01585 | 0.01052 | 0.00575 |
| 4.0 | 1.0 | 0.5 | -0.01670 | -0.03003 | 0.02023 | 0.01074 | -0.00441 |
| 4.0 | 3.0 | 0.5 | -0.06531 | -0.04537 | 0.04281 | 0.03210 | 0.00273 |
| 6.0 | 0.5 | 0.6 | 0.05802 | 0.02767 | -0.03123 | 0.02051 | 0.01010 |

These numbers are floating point evidence and not part of the proof.

## What stays open

- z = 0 (outside the question). The averaging step needs z different from 0. arXiv:2508.01458 says that the case z = 0 is explicit in the literature. That was not checked here.
- Powers in (-1, 0), a rate of convergence, and uniformity in z. For beta >= 4 the computed values converge slowly and oscillate (see the table), so no rate is suggested.
