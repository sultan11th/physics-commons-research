# Log

- 2026-12-27 15:14 UTC. Read the problem and the proposal note. No earlier answer in the public issue search.
- 2026-12-27 15:18 UTC. First numerical run failed because the chosen Python had no mpmath. Repeated with another Python.
- 2026-12-27 15:18 UTC. Tested a corrected polynomial with geometric end amplitudes. The spread stays bounded in the sizes tested, while the uncorrected design grows.
- 2026-12-27 15:20 UTC. Direct eigenvalues at N=33 and N=49 agree with the certificate. Parameter y=0.15 and y=0.6 fail.
- 2026-12-27 15:22 UTC. Dead end: odd corrector degree loses positivity at n=1600.
- 2026-12-27 15:23 UTC. Sizes up to N=2881. Computed the parameter window and the predicted finite spread at the crossing of the two branches. The asymptotic proof is not written yet.
- 2026-12-27 15:24 UTC. Triage closed.

- 2026-12-27 19:53 UTC. Prior-work search in papers, citing papers, public issues, theses, GitHub and Zenodo. No source found for a bounded spread at the full exponent. The tuning idea and the exponent of least radiation are already public. Two repository pages and one report could not be opened.
- 2026-12-27 19:58 UTC. Replaced the asymptotic plan by an exact construction: integrate from -1 to open a gap, then divide by the two real zeros. No saddle point analysis is needed.
- 2026-12-27 20:02 UTC. First test: positive log-concave amplitudes and bounded spread. Three large sizes failed from lost digits in a one-sided recursion. Computing one half and reflecting it cured this.
- 2026-12-27 20:06 UTC. Wrote the checker. Claim 4 failed at first, because its thresholds were guesses made before the computation (7.67 and 1e-719 for 1000 sites). They were replaced by the computed values, rounded outward.
- 2026-12-27 20:08 UTC. Independent random tests: two runs with K=3 failed. The cause was a root finder in the test script that had not converged. With bisection 12 of 12 agree.
- 2026-12-27 20:10 UTC. Wrote the proof. Repeated the public issue search and the prior-work searches. Nothing new.
- 2026-12-27 20:11 UTC. Read the proof again line by line, wrote the other files and ran the full checker.
- 2026-12-27 20:23 UTC. A referee report listed six minor problems and no error in the proof.
- 2026-12-27 20:24 UTC. Fixed them. (1) Section 5 of the proof now gives the numbers for small spreads (bound at most 95.17, sufficient below 225), and the checker tests them. (2) The product rule for log-concave sequences is named as the PF2 closure and proved by Cauchy-Binet in the text. (3) Displayed widths are rounded up exactly. (4) Claim 5 says which detunings are meant and that it is a comparison at one size. The checker now also certifies the corrected design at N=810. (5) The rate is written with O(log(2+B)) in the title and README. (6) Checked again: the proposers' repository has one commit, and no public issue names this problem.
- Same step. The bounds of Theorem 1 are now compared as intervals, and decimal thresholds are rounded to the safe side. The full checker passes.
- Same step. Correction: the earlier repeats of the search did not read the comments of the proposal thread, because the script was called with a wrong argument order. Read now: one automatic message, no solution.
