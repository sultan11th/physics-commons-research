# Log

- 2026-12-27 09:48 UTC. Read the problem statement and the proposer's two propositions.
- 2026-12-27 09:50:00 UTC (file record). Found a two-point construction with three fast poles that changes the autocorrelation only in its fast part. Tested it at 120 digits for pole scales 10 to 320. All class conditions held, and the L2 gap scaled as the inverse square root of the pole scale. This points to the answer No.
- 2026-12-27 09:50:42 UTC (file record). Checked the construction independently with matrix exponentials and an exact Gaussian divergence at N = 60. The results agreed.
- 2026-12-27, between 09:48 and 09:51 UTC (exact time not recorded). Three literature searches found no minimax rate for this problem.
- 2026-12-27 09:51 UTC. Triage finished. The uniform error terms are not written yet.

## 2026-12-27 10:22 UTC. Prior-work search
Searched papers, citing papers, public issues, theses, GitHub and Zenodo for a minimax rate for this problem. None found. The closest results are Proposition 2 of the proposal (rate (log N)^(-3/2)) and Theorem 4 of arXiv:1508.00076 (shrinking step). Three documents could not be downloaded (theses of G. Jung and M. Reiss, a preprint of Ferrazzano and Fuchs). The citation list of arXiv:1508.00076 was not available.

## Work session, 2026-12-27
Times below come from file records and clock readings of the session. Where a step has no record of its own, the interval is given.
- between 10:22 and 10:27 UTC. Found that the true rate is much slower than the inverse square root of log N. Matching autocorrelations at the integers is a polynomial interpolation problem in exp(-lambda). Nodes proportional to j^4 kill the first log N / 8 lags with bounded weights and need rates only up to about 4 log log N.
- 10:27 UTC. Tested this pair of kernels at 60 digits for M = 1 to 20. All weights were positive, all class conditions held, and the L2 gap times the square root of the largest rate stayed near 0.0063.
- between 10:27 and 10:31 UTC. Four fresh web searches (double logarithmic rates, stability of the Carlson theorem, Laplace inversion from equidistant samples, theses) found no such result.
- between 10:27 and 10:31 UTC. Proved a matching upper bound with a stability estimate for functions of exponential type 3/2 in a half-plane. The earlier idea that the difference of autocorrelations is a power of 1/N at small times turned out to be false, and only a power of 1/log N is true.
- between 10:31 and 10:32 UTC. Wrote the full proof of both bounds and the checker. The first run of the checker failed two checks. One compared an interval endpoint with the exact boundary value 1.2125 and now uses fractions. The other was the negative control, which moved the node with the smallest weight and used a guessed threshold. It now moves the first node and compares with the unperturbed value. All checks pass.
- 10:32 UTC. Repeated the prior-work search for the exact claim: citation lists of arXiv:2402.11705 and arXiv:1508.00076, web searches for double logarithmic rates, stability of the Carlson theorem, the Hausdorff moment problem, theses, personal pages and Zenodo. Nothing gives the result. The nearest new find is arXiv:0705.1235.
- 10:33 UTC. A linear program that shares no code with the proof gave a worst case whose inverse square grows linearly in log m for m up to 64, as the theorem predicts.

## 2026-12-27 10:44 UTC. Revision after an internal review
The review found no fatal problem and listed seven points. All were addressed.
- Lemma 2: the rounded quotient 0.01072 did not support the stated difference 0.0076. It is now 0.010729. The constant 0.0152 is unchanged.
- The checker now prints its running time to the same stream as the rest, and its output was saved again.
- Claims 4 and 5 are marked everywhere as proved in the text with lemmas tested by the program. In addition the constants of the upper bound were made explicit (A_1 < 6.1e5, A_2 = 2.5e9, F = 9862, A = 2.6e9) and are checked in interval arithmetic.
- Opened arXiv:2401.15178 and arXiv:2106.01471 and added a comparison with both. Neither gives the result.
- Lemma 6: named the Phragmen-Lindelof principle and added its short proof.
- This log: steps that shared one time stamp were separated, with times from file records where they exist and intervals where they do not.
- The divergence is now computed exactly for N = 3, 40 and 60 with M = 1. The case M = 2 is now tested at N = 2981, the first sample size where the theorem uses it, by a second order expansion with a remainder bound.
- The public issue search was repeated at 10:42 UTC. No other issue names this problem, and the proposal has one automatic comment.
