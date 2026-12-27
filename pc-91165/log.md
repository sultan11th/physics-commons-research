# Log

- 2026-12-27 09:30 UTC. Read the problem entry. No earlier answers are listed.
- 2026-12-27 09:34 UTC. First numerical run. One script was too slow and another used a Python without mpmath. Stopped at 09:44 and rerun at smaller size.
- 2026-12-27 09:44 UTC. Grid check of the contour inequality needed for the lower construction. It holds with margin about 0.07 to 0.09 on circles through the gap between the first two pole bands. This is a grid check, not a certificate.
- 2026-12-27 09:45 UTC. Candidate exponent computed as a harmonic measure, 0.94864023639844292137.
- 2026-12-27 09:47 UTC. Multiprecision slopes of an L2 version of the problem down to tolerance 1e-600. Last slope 0.947682, fitted limit 0.948510. In a test case with B=[0.48,0.5] the fitted limit is 0.946904 against a predicted 0.947205. The alternative candidate is at most 0.940091 there.
- 2026-12-27 09:48 UTC. Proof sketches for both bounds written down. Constants, the measure construction and interval certificates are still to be done.

- 2026-12-27 10:51 UTC. Prior-work search finished. No public source states this exponent. The closest earlier result is the accepted solution of PC-90396 (issue 3557), which proves for the same type of kernel that only the first pole band sets the singular-value rate. It does not treat a target column or an ambiguity exponent. A thesis remark that the exponent can differ from the harmonic measure must be addressed in the proof.

- 2026-12-27 11:52 UTC. Session for the proof started. No public issue names this problem.
- 2026-12-27 11:56 UTC. Proof found for general bands. The level sets are convex by a sign argument, so no numerical certificate of the dilation property is needed. The lower bound was moved to the dual side, which replaces the planned explicit construction of mixtures.
- 2026-12-27 11:58 UTC. Fresh web searches and a list of papers that cite arXiv 1907.13325 and 2411.11649. One related record found (Zenodo 25298755, a different problem). No source states this exponent.
- 2026-12-27 11:59 UTC. Lemmas tested on 300 random band pairs without a violation. Two further band pairs with predicted exponents 0.69197 and 0.60781 agree with multiprecision slopes.
- 2026-12-27 12:00 UTC. First run of the checker failed in claim 1. The stated lower end 0.94864023639844292137 was a rounded value and lies above a. Corrected to 0.94864023639844292136. In claim 5 an arbitrary tolerance on the brackets was replaced by a limit on the fitted slope and by a control with a rival exponent.
- 2026-12-27 12:01 UTC. All five claims pass in 23 seconds.
- 2026-12-27 12:03 UTC. Proof written in full and reread for edge cases, uniform constants and exchanged limits. Public issue search repeated, nothing new.

- 2026-12-27 12:27 UTC. Revision after an independent report, which found no gap in the proof. Changes: the checker lines for claims 2 to 5 now say what is proved in the text and what is only checked. Lemma 3 now covers the level c = a, so it agrees with claim 2. The checker tests the band condition against an enclosure of 2 pi, tests R_F at zero and extreme arguments, and has one dead line removed. The rival value is now computed in two ways. The remark on the thesis of Hovsepyan was compared with its text again and made more precise.
- 2026-12-27 12:27 UTC. Least-squares runs at tolerances 1e-100, 1e-200 and 1e-300 with two node counts each (runs/l2_deep.log). They support the formula for the test bands [3,6] and [1/2,9/10]. For the bands of the question they do not separate a reliably from nearby values, and the texts now say so.
- 2026-12-27 12:27 UTC. Checker rerun, all five claims pass in 23 seconds. The text of the proposal is unchanged and still under review. The public issue search shows no result on this problem.
