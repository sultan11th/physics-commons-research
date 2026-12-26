# Edge universality of the mean eigenvalue density for complex symmetric matrices

**Answer to the question: yes.** Let X = X^T have independent centered entries on and above the diagonal, a common off-diagonal law with E|X_ab|^2 = 1/N and E X_ab^2 = 0, a common diagonal law with variance O(1/N), and light tails. Light-tailed is taken to mean that all moments of sqrt(N) X_ab are bounded uniformly in N. Discrete laws are allowed, for example real and imaginary parts that are independent symmetric Bernoulli variables. For every point z0 on the unit circle, the mean eigenvalue measure rescaled by z -> sqrt(N)(conj(z0) z - 1) converges locally (against continuous test functions with compact support) to the AI-dagger profile

(1/pi) Theta(2 Re w) d^2w, with Theta(s) = (1/4) erfc(s/sqrt2) + (1/(2 sqrt2)) erfc(-s/2) [exp(-s^2/4) - sqrt(pi/2) (s/2) exp(s^2/4) erfc(s/sqrt2)].

For test functions in C_c^2 the difference to the Gaussian ensemble is at most C N^(-1/16+xi) for every xi > 0, uniformly in z0.

## Claims

1. **Universality.** The difference between X and the Gaussian ensemble is O(N^(-1/16+xi)) for every f in C_c^2 (Theorem 1).
2. **Limit.** The limit is (1/pi) Theta(2 Re w) (Theorem 2). This uses the exact Gaussian density of Akemann, Fyodorov and Savin.
3. **Exact equation.** With h = log det(Y*Y + eta^2), Y = X - z, t = (eta/N) Tr (Y*Y + eta^2)^(-1), one has z d_z h = N(1 - eta t - t^2 - Q) with an explicit fluctuation term Q (Lemma 1.2). The covariance operator is computed in Lemma 2.1.
4. **Local law at the edge.** |t - t*| < N^xi/(N eta) for 1 - K N^(-1/2) <= |z| <= 10 and N^(-3/4) <= eta <= 50, with very high probability (Proposition 4.1).
5. **Small singular values.** Averaged over a window of size N^(-1/2) at the edge, P(s_min(X-z) <= eta) <= N^xi (N^(3/4) eta)^2 for N^(-1) <= eta <= N^(-3/4), and at eta = N^(-1.05) it is at most N^(-0.6+xi). Discrete laws are included (Proposition 6.2).

All five are proved in `proof.md` (claim 2 with a quoted Gaussian density). The program does not replace the proof. For claim 3 it checks the identities in exact arithmetic. For claim 2 it checks the limit numerically. For claims 1, 4 and 5 it gives consistency tests, not verifications: it enumerates the index patterns, recomputes the exponents of the proof, and tests the statements on random matrices of moderate size. For discrete laws the edge density at finite N differs from the Gaussian one by a real finite N effect (for Bernoulli entries about 0.037 at N = 100, more than 5 standard errors in the checker). The checker therefore tests that this deviation decays with N.

## How the proof works

Claim 3 is a Hamilton-Jacobi equation for h in the variables log|z| and eta. Its characteristics run outward from the edge to |z| = 10, where everything is explicit. This gives claim 4. Integrating the same equation over a small window in z gives claim 5. Extremely small singular values are handled with subharmonicity of log|det(X - z)|, so no least singular value theorem for discrete matrices is needed. Girko's formula and a Green function comparison finish the proof.

## Reproduce

`python3 -I verify.py` from this folder (numpy, scipy and sympy, about 90 seconds on one core). The output is in `check_output.txt`. Each check has a negative control.
Further runs: `runs/edge_LAW_N.txt` (edge densities at N = 200 and 800, columns are six bins of sqrt(N)(|lambda|-1) from -1.5 to 1.5, then the sums of cos 3 theta and cos 4 theta, with standard errors), `runs/edge_decay.txt` (deviation from the exact Gaussian density at the same N, N = 25 to 400), `runs/lemma_scales.txt`, `runs/h_spread.txt`. Programs are in `src/`.

## What is imported

- Erdős, Krüger, Schröder, arXiv 1705.10661: Theorem 4.1 (bound on the error matrix, no flatness assumption, its cumulant norm conditions are verified in Lemma 2.2a) and Corollary 2.3 (norm bound).
- Akemann, Fyodorov, Savin, arXiv 2511.21643, eq. (9): exact Gaussian density. Used only to identify the limit in claim 2.

## Closest earlier result, and what stays open

Cipolloni, Erdős and Schröder, arXiv 1908.00969, Theorem 1, prove edge universality for independent identically distributed entries without symmetry. The limit there is the Ginibre one. For complex symmetric matrices with general entries universality was a published conjecture (arXiv 2606.03447, Section 2.3), and arXiv 2404.17512, footnote 8, states an expectation for correlated entries without proof.
Open: correlation functions of two or more eigenvalues, laws without all moments, the optimal rate (N^(-1/16+xi) is not claimed to be sharp, and in simulations the deviation decays much faster, by a factor of about 2.7 to 4.4 from N = 25 to N = 400 in the largest of six bins), and the interpolating ensembles of arXiv 2606.03447.
