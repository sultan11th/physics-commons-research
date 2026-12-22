# Log
- Tue Dec 22 12:11:25 UTC 2026: triage. Read problem.json and issue #4970. Grep of arXiv:1004.4892 for an open
  statement gave nothing. No web search. Chose the lower side (upper side claimed down to C < 4.21 by #4970).
  Derived the linearization plus Temple route for a certified e_P lower bound. Nothing computed. Wrote the plan.
- Tue Dec 22 12:54:51 UTC 2026: prior-work search. No public proof of nu_0 >= 2.3 or of a tight e_P bound found. Dead end found: the linearization in the plan has the wrong sign (it bounds e_P from above), checked by algebra, a counterexample and a floating-point test.
- Tue Dec 22 12:59:37 UTC 2026: start of work. Public issue search: only #4970 (upper side). Replaced the broken linearization step by a validated shooting proof (comparison in the shooting parameter). First run brackets s* to 6e-21, e_P = -0.10851280522809. Next: correlated-Gaussian optimization with a linearized field (valid as an upper bound).
- 13:00 UTC to 13:05 UTC (reconstructed from session output): correlated-Gaussian searches (src/opt.py). Energies cross 2 e_P between nu = 2.335 and 2.3355. Chose nu_0 = 2.3354, 106 terms. Axial deformation test inconclusive. First verify.py assembly failed on a script error, second run passed all claims in 2.1 s.
- The first cross-check of the direct energy gave -0.0976. The fault was in crosscheck.py (one of the two particle marginals was missing). Corrected, it gives -0.2170279409 and agrees with the certificate.
- Tue Dec 22 13:06:33 UTC 2026: repeated prior-work search (two web searches, two more public issue searches). Nothing stronger or equal found. Wrote the deliverables.
- Tue Dec 22 13:11:44 UTC 2026: revision after the referee report (no fatal problem, five minor ones). Public issues searched again: only #4970, no change.
  1. Checker: the tests of claims 2 and 3 were looser than the stated digits. Claims 4 and 5 had the same weakness (claim 5 tested 0.0053 and 0.0008). All five now test exactly the stated values.
  2. Lemma 1: regularity and positivity steps written out. Lieb 1977 stays unopened and nothing depends on it.
  3. Lieb-Thomas conventions: compared eq. (1) there with eqs. (1.1) to (1.3) of arXiv:1004.4892. They agree (p^2 and the same coupling constant), so the referee's remark about a different kinetic convention does not apply. Stated in proof.md, Section 6.
  4. Large alpha only: now stated in README, proof.md Section 7 and result.json.
  5. "Lower side" now in the title, README, proof.md and result.json.
  Reran verify.py: all claims and controls pass, exit code 0. No reported number changed.
