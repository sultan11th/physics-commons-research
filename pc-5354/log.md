# Log (UTC, 27 December 2026)

Note on times. In the first version of this log several entries were written together at the end and carried one common time stamp. The times below are corrected from the modification times of the programs and output files. Where no file fixes the time, the entry says so.

- 12:22 Start. Read the problem, the plan and the prior-work search. Public issue search: no issue on this problem.
- 12:28 to 12:29 Order-d^2 flow of the 8-field model written and the O(4) fixed point solved (eta = 0.0437).
- 12:29 Stability matrices, finite-mass tests, independent brute-force O(4) program. Finding: ratios and sums hold on the decoupled subspace. Generic light-heavy couplings break the ratios and keep the sums, so the ratio claim was restricted.
- 12:30 Exact LPA algebra (determinants 6669/1024 and -27/64) and full-potential LPA spectrum. The first run of the spectrum program failed for lack of a starting point and was fixed by raising the order step by step.
- 12:30 Critical trajectories. Raw ratios g1:a2:b1 go to 1:1:-2, unit-mass ratios go to 1:1:2.
- 12:33 to 12:34 Checker assembled. First runs failed in claims 3, 4 and 5 (a heavy coupling not set to zero in the uniqueness test, contour aliasing in two O(4) reference formulas, a random model without the terms that produce the 1/P^2 correction, a name clash). Causes fixed, all claims pass.
- 12:34 to 12:35 Closing search: public issues, citing papers, theses, web and repositories. Nothing public answers the question.
- Between 12:35 and 12:38 (no separate times recorded) Proof, README, sources and result file written. The LPA theorem was extended to a uniform Z. Uniqueness in unit-mass normalization was found to be only local, because heavy exchange is not suppressed there, so it is not claimed.
- 12:39 Full checker run, all claims pass.

## Revision after a reviewer's report

- 12:48 Report read. Public issue search repeated: no issue on this problem.
- Between 12:48 and 12:50 (one editing step) Changes: uniqueness of the sextic LPA fixed point now reads "up to the marginal (H^2)^3 coupling" everywhere, with the line of fixed points added to claim 3 of the checker. Typo "two fields" corrected to "four fields" in the order-d^2 truncation. Decoupling theorems hep-th/9404156 and hep-th/9401104 added. The statement on the approach rate of arXiv:1412.8026 is now derived from that paper's equations. A remark on terms with one field H was added. The README says that the core argument is short and what is a corollary of earlier work. This log was corrected.
- Same step. The Supplemental Material of the source was requested from the publisher and refused (HTTP 403), so the anomalous N_f=2 terms remain uncompared. Instead the anomaly-free part was compared with the printed Eqs. (17a)-(17e) of the paper at N_f=2. Exact agreement, added to claim 2 of the checker.
- 12:50 Full checker run after the revision, all claims pass.
