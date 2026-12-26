# Log (UTC)
- 2026-12-25 22:51. Read the problem entry, the proposal and the public issue on it. No solution has been posted.
- 2026-12-25 22:52 to 22:54. Read the sources and searched for newer bounds. Found none better than 10^{-5000}. Ran two floating-point probes: lengths of
  the first parameter branches near a = 2, frequency of central returns, and the return map of the tent model.
- 2026-12-25 22:54 to 22:56. Tested the pullbacks of the starting disc for complex parameters (no failure in the sample, least modulus 1.197)
  and the modulus recursion for 2,984 random parameters (no violation).
- 2026-12-25 22:56. Computed the measure budget. If the estimates are proved, the branch with n = 10 keeps about 4.9e-6 in lambda.
  This is a heuristic figure, not a proved bound.
- Dead end: the paper of Martens and Nowicki (arXiv math/9606220) could not be opened, because no PDF text tool is available.
- 2026-12-25 23:05. Prior-work search. No public proof of 10^{-6} found. Correction to the earlier entry: 10^{-5000} is not the best public bound.
  The 2012 thesis of Yu-Ru Huang proves a relative measure of 1.58382e-16 on an interval of length 4.06e-6, so about 6.4e-22. Shishikura announced a puzzle
  approach in 2012 and 2013. Only the abstract was found.
- 2026-12-25 23:05 to 23:42. Main session. The nest recursion of the plan was replaced by a scheme with one base domain and full branches only, with parameter pieces from
  a fixed point equation. Dead ends on the way: round discs fail for complex parameters, because return pieces spiral into the corner (the multiplier is not real).
  Fixed by a coordinate with a parameter-dependent power at the corner. Excluding all late central returns inside one level needs control of chains of close returns.
  Fixed by passing to a new level at such a return. First complete budget with outward rounding: 0.0053, then 0.0087, then 0.0120 after a finer loss recursion.
- 2026-12-25 23:45 to 23:52. Checker complete. Line by line comparison of proof and program led to four repairs in the program: the loss fraction in a is now converted with the smallest density
  d lambda / d a of each piece, the root on the round disc for words that are prefixes of w has its own check, the size of W in the corner coordinate has an explicit upper limit, and monotonicity in the loss tables is enforced. The total stayed at 0.01194.
- 2026-12-25 23:46 and 23:52. The first version of the independent sampling test had a wrong inverse branch in the test itself. Fixed. Monte Carlo runs of the real process stay below the loss bounds (72 runs, largest ratio 0.551, see runs/independent_tests.txt).
- 2026-12-25 23:53 to 23:58. Fresh public searches (exact claim, personal pages, data archives, general theorem) and the public issue search. No bound above the thesis value 6.4e-22 found. Buff and Hubbard give a qualitative puzzle proof. Galias quotes only 10^{-5000}.
- 2026-12-26. Proof written in full. One-core run of the checker: 3 min 22 s, exit code 0.
- 2026-12-26 00:03 UTC. Test of Proposition 1 at complex parameters. A first version in double precision reported 10 violations of the bound for the central domain. All had bounds below 6e-10, where double precision cannot resolve the quantity. Recomputed with 60 digits the ratios are below 0.05.
  The published test uses 60 digits below 1e-7. Final result: 3226 level changes, no violation.
- 2026-12-26 00:03 UTC. Final run from a clean copy: same output, exit code 0. Final public issue search: no solution posted for this problem. Verdict: candidate, full solution.
- 2026-12-26 02:05 to 02:13 UTC. Revision after a referee report with eight remarks.
  (1) Lemma 9 used hypothesis (G4) for points s^i with i at least 2, where it does not apply as written. Repaired: (G4) now contains the condition sqrt(Re a) > R_A, the program checks it for every piece, and the proof uses Re sqrt(q) >= sqrt(Re q). A new 50-digit sampling test of the lemma with 18,000 points at complex parameters found no violation.
  (2) Rounding model written out in Section 9 of the proof. Default enlargement raised from 4e-16 to 4e-13 per operation. Complex roots, exponentials and logarithms are certified at run time from basic operations. Runs with other enlargements are in runs/inflation_runs.txt: at 4e-16 the numbers are the same, at 4e-12 only 66 pieces pass and they still give 0.01007, at 4e-11 the bound 1/100 is lost.
  (3) The term +1e-9 before a floor is removed, and the floors are taken after a factor below 1. (4) The cap 0.99999 is replaced by an assertion. The winding test accepts only +1, and the remaining real formulas have outward factors.
  (5) The thesis theorem was read again in the full text, formula (1.1). The programme page of Shishikura's 2012 talk links no slides, and this limit is stated. (6) A table in Section 8 lists every family of words with the set used and the program lines. (7) Claim 1 is worded as a test. (8) The dependence on Lyubich's theorem is stated in the proof, README and result file.
  All 217 pieces pass, the bound stays 0.01194, the largest change of a loss bound is 1e-5. One-core run 4 min 0 s, exit code 0. All sampling tests repeated with the new piece list, no violation.
