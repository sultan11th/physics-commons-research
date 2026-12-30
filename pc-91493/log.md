# Log (UTC)

- 2026-12-30 03:28 Read the problem entry and the main source. The extension to other exponents is stated there as not attempted.
- 2026-12-30 03:30 Maximised the largest eigenvalue of G over convex shapes. At most about 0.34 for 0 <= a <= 2. It passes 1 near a = 18.8.
- 2026-12-30 03:32 Checked the formula for G against a direct Hessian (error 5e-15). First interval probe finished for small r12 and got stuck
  for large r12, because the enclosures did not shrink.
- 2026-12-30 03:34 Tighter enclosures. The unrounded interval probe of tr G < 1 finished on the whole domain (51 million boxes). This is not a proof yet.
- 2026-12-30 03:35 Tested the probe on 120000 true shapes. The first run excluded about half of them. The cause was a wrong relabelling in the
  test script. After the fix none is excluded.
- 2026-12-30 04:01 Prior-work search (papers, citing papers, theses, repositories, Zenodo, public issues). No proof for exponents other than a = 1 found. Closest is Tomar, Theorem A.
- 2026-12-30 04:15 New plan with four parameters. One distance follows from planarity, which is monotone in it. All enclosures are values at corners.
- 2026-12-30 04:20 Unrounded version closes 0 <= a <= 2 in seconds and every slab up to a = 18.7675. The slabs around 18.768 do not close.
  They cannot, because the isosceles trapezoid degenerates near a = 18.76796 (mass ratio about 7922.3).
- 2026-12-30 04:25 Rounded checker written. All slabs up to a = 18.7679 certified. Tests on true shapes found no wrong exclusion and no wrong proof.
- 2026-12-30 04:28 The comparison of enclosures with mpmath failed once. The cause was the reference value in the test, which was cut on both sides.
  After the fix all 111587 bounds agree.
- 2026-12-30 04:32 Proof written. While comparing it with the program, the lower corners of r13 and r24 were cut at 1, and claim 5 now tests the printed digits. Rerun passes.
- 2026-12-30 04:36 Independent float test (src/chk5.py). Criterion (14), the signature of the Hessian and the matrix G agree in 70 cases.
  Newton's method finds one solution at a = 18.76 and three at a = 18.77 for the masses (7922,7922,1,1).
- 2026-12-30 04:37 Final prior-work search (issues, citing papers, web). Nothing public gives the result. A review comment on the proposal notes failure at a = 40. It is credited.
- 2026-12-30 04:38 Final run of verify.py and last consistency checks.
- 2026-12-30 04:40 Independent tests repeated against the final checker with new seeds (runs/final_*.log). Search of public issues repeated, no solution posted.
- 2026-12-30 04:55 Revision after the report. Tried to open the paper of Fernandes, Mello and Vidal. No open copy found. The range in its abstract (a >= 4/3) was read
  on the publisher's page. The conflict with claims 4 and 5 stays and is described with this range.
- 2026-12-30 04:55 Search of the cited author's records repeated. Nothing on other exponents. No public issue answers the question.
- 2026-12-30 04:57 verify.py: the two global rounding allowances replaced by outward rounding of each operation. All slabs close again with the same numbers of boxes.
  New in the program: symbolic proof of 52 identities of the reduction, and a 60-digit test of Lemma 8 (error 2.5e-23). Claim lines now say what is a written proof.
- 2026-12-30 04:58 New script src/chk6.py, a second look at claims 4 and 5 with separate formulas. 1000 exponents, one trapezoid solution each, the largest left side of (14)
  is 0.999993334 at a = 18.768. The three solutions for a = 30 satisfy the original equations with relative error 2.1e-30.
  The derivative test in it first failed (1.2e-20 against a limit of 1e-20). The cause was the truncation error of the difference quotient. It falls by the factor 10000
  when the step is 100 times smaller, as it must, and the test now checks this factor.
- 2026-12-30 05:00 Final run of verify.py, exit 0. All deliverables updated.
