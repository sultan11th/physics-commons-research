# Log

- 2026-12-28 06:45 UTC. Read the problem statement and the sources. No earlier full answer found.
- 2026-12-28 06:49 UTC. A slope bound that takes the larger slope over each family separately was tried first. It gave no usable result.
- 2026-12-28 06:50 UTC. Finite-step angle bound computed numerically. A root-finding error (the minus action is not monotone in the angle) was found and fixed, and the runs were repeated. All 63 tested pairs of radii then gave more than a quarter turn. Not rigorous.
- 2026-12-28 06:52 UTC. The slope bound for plus contacts alone exceeds a quarter turn in all tests with a at most 0.3. It fails at a = 0.45 for some b, and at a = 0.6. The weak-field limit has a closed integral above a quarter turn.
- 2026-12-28 06:53 UTC. Low values close to the disk were traced to coarse partitions. They rise with refinement.
- 2026-12-28 06:54 UTC. Triage finished. Next step is a proof of the negative answer.
- 2026-12-28 06:58 UTC. Prior-work search finished. No public answer found. The closest source is the analysis attached to the proposal (near-disk case and one box of radii). Existing constructions with two rational invariant circles concern walls without central symmetry and without a field.
- 2026-12-28 07:19 UTC (session start 06:59 UTC). Reduction rechecked. Exact formulas for the contact equation and for the minus action at the maximum found and tested. The ellipse comparison and the two step comparison work in all double precision tests.
- 2026-12-28 07:34 UTC. First interval covers fail near the weak field corner because of cancellation. Formulas rewritten without cancellation. The slabs that failed before now close.
- 2026-12-28 07:41 UTC. Corner rescaled by the field scale. It closes with a few thousand boxes, zero field included. A planned hand proof for the corner was dropped.
- 2026-12-28 07:42 UTC. Curvature at the extrema: the two degenerate second order conditions give exactly bd and -ad.
- 2026-12-28 07:45 UTC. All regions closed, the complete parameter square is covered. A face check degenerated at c=0 and was replaced by a separate statement with the factor c divided out.
- 2026-12-28 07:57 UTC. Self-contained checker written. Bugs found on the way: a coarser angle grid left one cell open, a rounding edge at c=0 left two cells open, and the audit had the maximum on the wrong side. All fixed.
- 2026-12-28 08:04 UTC. First complete run on one core passes. The known statement that the radius grows from b to a over exactly a quarter turn was weakened to at most a quarter turn, which is all that the proof needs.
- 2026-12-28 08:06 UTC. Independent test from the definition of the action first reported failures. Cause: it kept solutions with D<ab, which cannot be contacts. With this condition 2000 random cases pass.
- 2026-12-28 08:08 UTC. Search for prior work repeated (public issues, the proposal thread, the proposers' repository, web, citing papers, theses and personal pages). No answer to the question found. Deliverables written.
- 2026-12-28 08:10 UTC. Final run on one core: all six claims pass, four negative controls rejected, 129 s, exit code 0. Output saved.
- 2026-12-28 08:44 UTC (revision after the report). All points of the report handled.
  1. Rounding: the last subtraction in the test of region F and the denominator of the cubic remainder are now rounded outward.
  2. The derivative enclosure of the square root now contains 0 when its argument interval reaches zero.
  3. Decimal constants: the text says that they mean the nearest double, used on both sides of each border. The border tests for w and for chart P are now exact fractions. The border of chart P moved from 0.09 to 0.0899.
  4. The quantity that shared its letter with the number pi is now called chi.
  5. Section 6 and the rescaled formulas of region C are written out step by step. New exact identity test in src/identities.py: 114 identities hold, six wrong variants are rejected. A first version with symbolic algebra was slow and had a bug for expressions that are already zero. It was replaced by exact arithmetic in a prime field.
  6. The search now writes certificate.npz. The checker reads it and does not search. Sixteen damaged certificates were rejected in a separate test, two are part of the checker.
- 2026-12-28 08:44 UTC. Final run on one core (finished 08:42 UTC): all six claims pass, six negative controls rejected, 359524 boxes, 76 s, exit code 0. Independent test repeated with a new seed: 600 more cases, no failure. Public issue search repeated: no issue names this problem.
