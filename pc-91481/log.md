# Log

- 2026-12-30 01:01 UTC. Read the problem, its review thread and the public issue search. No earlier answer.
- 2026-12-30 01:04 UTC. Read the proposers' note in full.
- 2026-12-30 01:07 UTC. Derived a closed form of the deflection as a positive superposition over a density kappa. Set up a candidate counterexample that shifts both squared impact parameters by the same even function of the angle. First run failed with undefined values at the support edges.
- 2026-12-30 01:08 to 01:10 UTC. Dead end: base amplitude C of 0.02 and above fails the mass check, so it does not give a valid mixture in this solver. C of 0.005 and 0.01 passes. The closed form agrees with the original integral to about 1e-15.
- 2026-12-30 01:10 UTC. Dead end: large shifts (C=0.01 with eps 3 and -3, C=0.005 with eps 10 and 20) fail the mass check.
- 2026-12-30 01:11 UTC. Small shifts work (C=0.005 with eps 4, C=0.01 with eps 1 and -1). Computed densities are positive, third moments differ, and areas agree within numerical error at six angles. This is numerical evidence. The proof is not written yet.
- 2026-12-30 01:12 UTC. Wrote the plan.
- 2026-12-30 02:49 UTC. Finished the prior-work search (papers, citing papers, public issues, theses, GitHub, Zenodo, personal pages). No answer to the one-energy question was found. The closest source is Section 4 of the proposers' note. Dead ends: one 1975 thesis scan could not be read, and one personal page gave a 404 error.
- 2026-12-30 02:50 UTC. Checked the public issues again. No answer posted.
- 2026-12-30 02:56 UTC. Rewrote the construction in the variable before the shear. The shear then does not contain c, and log D is linear in c. This separates positivity from injectivity and gives explicit constants.
- 2026-12-30 03:00 UTC. First 34 digit test: c=1e-5, h=1e-10 w agrees with the original integral to about 2e-23. A test at c=0.003, h=2.8e-5 w showed errors near 1e-6. The cause was too few support nodes. The mass error fell from 1.5e-6 to 1.3e-9 with twice the nodes.
- 2026-12-30 03:03 UTC. First runs of the checker failed two claims. One tolerance was below the rounding level, and the angular quadrature was too coarse for small impact parameters. Replaced the quadrature by a double exponential rule and widened its range. Then all claims passed.
- 2026-12-30 03:07 UTC. Wrote the proof. Reviewed it line by line and corrected the notation of Section 9 and the domain of one function in Section 5.
- 2026-12-30 03:08 UTC. Repeated the search for prior work (public issues, citing papers, Zenodo, the proposers' repository, three web searches). No answer to the question was found.
- 2026-12-30 03:08 UTC. Added a check against formula (10) of the note. It holds to 12 printed digits.
- 2026-12-30 03:10 UTC. Finished the deliverables.
- 2026-12-30 03:44 UTC. Revision after an independent report, which found no gap in the proof. Section 5 of the proof stated delta<6.4, which does not give the quoted coefficient 3.65. The bound is now delta<6.29 (exact upper bound 6.2881), and the checker tests 6.29, 3.65, 7.48 and the resulting factor 3.8 in exact arithmetic. The checker now also tests the value 0.0058 used in Lemma 9 instead of 0.006. The result file now credits the proposers' note for the equal-area shift.
- 2026-12-30 03:44 UTC. Reran the checker. All five claims pass. The public issue search shows no answer by others.
