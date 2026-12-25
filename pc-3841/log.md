# Log
- 2026-12-25 03:00 UTC. Read the problem entry (no earlier issue exists) and arXiv:1606.06507, sections II, III, VI and VII.
- 2026-12-25 03:00 UTC. Started a weak-coupling probe (k much smaller than gamma) comparing the circuit with and without the extra contact.
- 2026-12-25 03:09 UTC. First probe confirmed the leading correlation of a one-qubit coherent store at k=1e-4 (0.994 of the predicted value). The run stopped at its time limit before the other k values. Rewrote it with dense parallel solves.
- 2026-12-25 03:11 UTC. Second probe: with the extra contact a one-qubit auxiliary reaches 0.978 of the predicted coherent gain at k=1e-3. Without it no run passed the predicted ceiling 0.798. The order-k optimum was confirmed as unique.
- 2026-12-25 03:11 UTC. Three public searches found no later result on the second auxiliary contact. Decision: attempt a weak-coupling proof that the extra contact helps.
- 2026-12-25 13:03 UTC. Prior-work search on the strict separation between the two circuits. Twelve web searches, the citation list of arXiv:1606.06507 (16 entries), Zenodo queries and a public issue search. No source settles the question. Known ingredients to cite: the factor sqrt(2/pi) for the sign of a quadrature (arXiv:1206.5734) and classical dilations for self-adjoint couplings (arXiv:1811.11784). One paper (arXiv:2607.04320) could not be opened.
- 2026-12-25 13:03 UTC. Session start. Public issue search: 0 issues on this problem.
- 2026-12-25 13:08 UTC. Found an energy identity that removes every drive, and an exact removal of C' in the stochastic form. Random tests of both passed.
- 2026-12-25 13:10 UTC. Closed form of the one-qubit circuit with M derived.
- 2026-12-25 13:13 UTC. First checker run: two failures. One was a sign error in the checker for trace parts (corrected, the reduced equation was right). The other was a remainder constant 9 that the crude estimate could not support (replaced by 12).
- 2026-12-25 13:15 UTC. Second run passed all six claims. Public issue search again: 0 issues.
- 2026-12-25 13:16 UTC. Adversarial search without M over contacts, phase, drive and auxiliary (dimension 2 to 4, 30 starts, 70 s each, stopped by time). Largest scaled gain 0.498, below the ceiling 0.798. Dimension 4 and small coupling were not converged. A record filter approaches 0.798 from below.
- 2026-12-25 13:17 UTC. Fresh web searches (three) found no result on the second contact. Opened arXiv:2607.04320, which had been unread. It treats one driven qubit without a feedback loop.
- 2026-12-25 13:20 UTC. Full proof written, with an independent test of the first-order lemma against the full master equation.
- 2026-12-25 13:21 UTC. Added an exact check of the five-equation matrix. Final checker run passed all six claims. Public issue search: 0 issues.
- 2026-12-25 13:38 UTC. Revision after a referee report (no fatal problem, seven minor items). Public issue search: 0 issues.
  1. The range of auxiliaries is now stated exactly: any finite dimension, and bounded operators in infinite dimension.
  2. With time-dependent controls the lower bound is stated for the time-averaged population.
  3. The open sentence of the source is quoted.
  4. The convention is stated: the k of the source is half the k used here. Checked against the dissipator in the source.
  5. It is stated that M = sqrt(R) sigma_- is stronger than the bounded contacts by (R/k)^(1/2), and that nothing is claimed for a bounded M.
  6. The sketch for bounded operators in infinite dimension is replaced by a full proof (Lemma 8).
  7. The size of the gap and the range where it is proved are stated in the README, the proof and the result file.
  The checker was rerun without changes to it: exit code 0, all six claims pass.
- 2026-12-25 13:38 UTC. Correction to this log: the entries dated 13:08, 13:10, 13:13, 13:16 and 13:17 UTC carry approximate times, written afterwards and not read from the clock. The order of the steps is right.
- 2026-12-25 13:38 UTC. Correction to the source list: of arXiv:2607.04320 only the abstract and the opening lines were read, not the first pages.
