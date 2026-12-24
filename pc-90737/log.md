# Log (UTC)
- 2026-12-23 22:34 Read the problem entry, the proposal and its thread. No posted solution.
- 2026-12-23 22:34 to 22:37 Searched for newer work. Opened the 2D ground-state paper with the two-copy method. Derived a positive-temperature version of its infrared bound.
- 2026-12-23 22:37 First exact check used the zero-temperature constant G/4 and failed at beta = 1 on rings. The correct finite-temperature constant is G/2, and all cases satisfy it.
- 2026-12-23 22:37 to 22:44 Scanned the final inequality in three dimensions. The non-condensed fraction stays below 0.923 at 12 fillings (floating point). Two rows were optimizer failures. Finer grids confirmed the worst points.
- 2026-12-23 22:45 Checked the remaining finite-temperature inequalities and the double-commutator formula by exact diagonalization. No violation. Confirmed the open statements in the two papers.
- 2026-12-23 22:46 Decision: attempt a full proof.
- 2026-12-23 22:56 Prior-work search done. The full statement was not found. The two-copy trace comparison for Gibbs states is already public (D'Ambrosio, Hexagon 2612.05908v2), so it must be credited. A test on 3 to 5 sites showed that bond correlations are not monotone in the couplings, so the 3D ground state does not follow from the 2D theorem that way.
- 2026-12-23 22:57 Session start. Derived the finite-volume inequality again. Found that the energy moment can be dropped and that the trial-state bound removes the chemical potential. Two parameters remain.
- 2026-12-23 22:57 to 23:02 Floating-point scan of the two-parameter inequality. It closes at every density, worst value 0.922 at half filling. Added an explicit thermal term through a splitting of the denominator, so the inverse temperature threshold is explicit.
- 2026-12-23 23:02 to 23:03 Certificate search (35 s, 83 cells). Wrote the checker with a different bound for the supremum.
- 2026-12-23 23:03 to 23:06 Checker failed claim 3. Cause: wrong signs of the two energy moments in the test code. Fixed, all claims pass.
- 2026-12-23 23:06 Audit found an error in the constants of the small-density lemma (a missing thermal term and a rounded coefficient). Corrected, the bound moved from 0.914 to 0.918.
- 2026-12-23 23:07 Cross-check at 150 random points with separate code, no violation. Final search for prior work, nothing new.
- 2026-12-23 23:10 Proof and deliverables written. Checker rerun on the final files.
- 2026-12-23 23:34 Received a report on the first version. No fatal problem, eight minor points.
- 2026-12-23 23:34 to 23:38 Handled the points of the report.
  1. Checker: the upper bound of gamma is cut at 1 and 1 - gamma at 0.
  2. Checker: squares are written as products.
  3. Checker: printed bounds are rounded outward.
  4. Certificate: finer momentum grid in the 11 tightest cells. The smallest certified value rose from 0.0201 to 0.0235 (0.02 is needed). Cells and multipliers are unchanged.
  5. Tried to open the 1978 paper of Dyson, Lieb and Simon. It is closed access. A copy on a third-party site of unclear origin was not used. The texts say that the paper was not opened.
  6. Added credit to Ginibre and to Benassi, Lees and Ueltschi next to Lemmas 1 and 5. Read the trace-comparison section of D'Ambrosio in its source.
  7. Added a test on the 3 by 3 by 3 torus with at most 3 particles. The first choice of states failed the tolerance 1e-4. The error was proportional to the weight of the 3-particle sector (1e-4 at worst), so it came from the truncation. More dilute states (weight below 1e-6) pass. Added a direct test of the trace comparison on two copies of rings.
  8. Added the advice that an independent expert should read Lemma 2 and Lemma 3 first. This reading has not happened.
- 2026-12-23 23:38 Public issue search repeated, nothing new. Checker rerun, all claims pass. Verdict unchanged.
- 2026-12-23 23:41 Credit made more precise after a separate check: the thermal trace comparison and its second variation are credited to D'Ambrosio in the proof, the README and the result text.
- 2026-12-23 23:54 A separate priority search found nothing public that proves the claim. Credit extended: the overall plan and the zero-temperature forms of Lemmas 2 and 3 are Misaki's. Sankovich, Mishra and Senthilkumar, and Aizenman et al. added to the comparison.
- 2026-12-24 00:02 Two separate checks of the proof (core lemmas proved again, second half and certificate checked with other code) found no error. Lemma 10 now has an explicit constant. A limit in the proof of Theorem 2 is stated exactly.
