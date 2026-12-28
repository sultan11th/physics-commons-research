# Log (UTC)

- 2026-12-27 17:43. Started. Read the problem statement and the review thread. No earlier answer is recorded.
- 2026-12-27 17:46. Scanned the three shooting parameters in floating point. One stationary trajectory found. Some Newton starts did not converge, so the scan is only evidence. 200 random starts of a binned search gave one profile.
- 2026-12-27 17:48. First interval exclusion prototype was too slow and used an unsound lower floor on the field. First finite R search was badly scaled and mostly returned infeasible points. Both were replaced.
- 2026-12-27 17:50. Enlarged the parameter box after rechecking the bound on b. Seven of eight slices closed outside a cube of radius 0.02. The last slice did not finish.
- 2026-12-27 17:51. The bound z(0) <= 0.9195 makes the last slice unnecessary. Exclusion works to radius 0.005 and stalls at 0.002.
- 2026-12-27 17:52. Interval Jacobian prototype on the cube of radius 0.005 gave norm 0.911, below one. All computations so far use plain double precision without outward rounding, so they are not yet a proof.

- 2026-12-27 18:03 UTC: prior-work search finished. Literature, citing papers, public issues, theses, GitHub and Zenodo searched. No uniqueness or selection theorem found. Dead ends: the 2007 paper of Nagaoka and Wrulich and one Liverpool thesis could not be opened.

- 2026-12-27 18:03 UTC: main session started. Public issue search: no issue on this problem.
- 2026-12-27 18:03 to 18:16 UTC, in this order. (1) Rederived the reduction with concave functions instead of measures. No gap found.
  (2) New a priori relations between the three parameters (a range for D from the start value, a range for b from D, a lower bound for P(0)). They cut the exclusion to about 1.1 million box steps (rough estimate for the earlier prototype: 40 million).
  (3) Search program for the subdivision, radius 0.005. (4) Weighted norm for the injectivity test: 1000 sub-boxes are enough, factor 0.8201.
  (5) Checker with outward rounding. First run failed on claims 2 and 3. Causes: a cruder bound for the integral of t^2 than in the search, and a wrong preconditioning matrix typed in by hand. Both corrected, then all claims passed.
  (6) Second order step for the constants. (7) Independent C++ cross-check of the exclusion passed. Random starts, finite differences and 50 digit root tests passed.
- 2026-12-27 18:16 UTC: repeated the search for prior work (four web searches, citing papers, public issues, the proposers' repository). No uniqueness result found. Dead end: a Fermilab talk by Ho on minimizing the TME (found through a search) is behind an access check and could not be opened.
- 2026-12-27 18:21 UTC: proof written. Final checker run passed with two Python interpreters, same output.
- 2026-12-27 18:21 UTC: last public issue search and last look at the proposal thread and the proposers' repository: nothing new. Deliverables finished.
- 2026-12-27 18:37 to 18:39 UTC: revision after a referee report. The report found no gap and listed minor points. Changes:
  (1) All printed bounds of the checker are now rounded in the safe direction. The old output had M<1.1719 (computed 1.17192) and a cap time 0.6924 (computed 0.69238), both rounded to nearest. No claim used the printed digits.
  (2) Second order step: when P may be negative, the derivative of max(P,0) is now enclosed by the hull of P' and 0. Before, the enclosure was valid only because b^2t^2+z^2 increases there. The upper bound for f_*(1) changed from 0.159613 to 0.159612. The other constants did not change.
  (3) proof.md: the cube is stated to have the double precision end points of the checker. The proof of Lemma 12 now spells out the derivative almost everywhere and the measurability.
  (4) The random tests print their seeds. The 120 random starts are two runs of 60 with seeds 1 and 2. All tests were run again and passed.
  (5) Another search for the 2007 paper of Nagaoka and Wrulich found no open copy. README.md names the two sources that could not be opened.
  (6) Checker run again: all claims pass, all negative controls rejected, exit code 0.
- 2026-12-27 18:38 UTC: proposal thread (one automatic comment), public issues (none on this problem) and the proposers' repository (one commit) checked again. Nothing new.
