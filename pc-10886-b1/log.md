# Log (UTC)

- 2026-12-31 08:45. Start. Read the problem, the plan and the prior-work search. Public issue search on PC-10886: one post on block B1 (#10056).
- 2026-12-31 08:45 to 08:54. Searches on Zenodo and the web for the exact claim. Nothing found.
- 2026-12-31 08:45 to 08:54. Went through the deletion induction, the block limit and the slab argument by hand. Changes against the plan: the torus for the plane sums is replaced by a Fourier bound in infinite volume. The classical infrared bound is replaced by a shift of the transfer matrix, which gives chi <= (1+xi)^2/J. The fourth-cumulant constant is smaller, because a pair at distance D/2 instead of D/3 is available.
- 2026-12-31 08:54. verify.py written. All five claims pass and all negative controls fail as they should.
- 2026-12-31 08:58. proof.md written in full.
- 2026-12-31 08:58 to 09:00. Independent test with separate code: 280 random phi^4 triangles (3D grids at two resolutions, site-dependent parameters) and random 4 x 4 Ising tori. Largest ratio 0.9954 for Theorem 2, 0.9918 for Lemma 3.1, 0.626 for Theorem 1. No violation.
- 2026-12-31 08:58 to 09:00. Correction: the plane-sum bound for unequal distances is already in #10056 (W1). The text now says so.
- 2026-12-31 09:00. Second public search (issues, Zenodo, citing papers, thesis and web pages). No new post, no overlap. Schrader 1976 and Yates 2026 added to the credits.
- Dead end: phi^4 with the inverse temperature as parameter at fixed single-site measure. It needs a bound of Cov(phi_x^4, F) by Cov(phi_x^2, F) that we do not have. Listed as open.
- 2026-12-31 09:01. Deliverables written.
- 2026-12-31 09:15. The report of an independent review arrived. Its main point is correct: Theorem 5 for Ising was listed as new, but it follows from (9.6) in Wang's paper, in a stronger form. The cause was that only the abstract page of that paper had been read.
- 2026-12-31 09:17. Read Sections 9 and 10 of hexagon 2612.07776v1. Corrected the credits: the deletion lemma, the remainders, Lemma 6.1 for Ising and Theorem 5 for Ising are Wang's. Theorem 5 is now stated in his stronger pointwise form with the field constant (9 kappa/8)^(1/2), and extended to phi^4. The earlier averaging proof is kept as Remark 6.3. Added Lemma 4.0 (the critical point of phi^4 is finite), the comparison with Demin, the classical bound nu >= 1/2, and the smaller corrections of the report.
- 2026-12-31 09:17. verify.py extended for the new form of Theorem 5 and Lemma 6.2, and a stale comment corrected. All five claims pass. Repeated the public issue and Zenodo search: no overlap with Theorem 4.
- 2026-12-31 09:32. A second report arrived. It found no fatal problem and listed text points. It also suggested a shorter route for the main proof.
- 2026-12-31 09:33. Main proof (Section 5) shortened along that route. The plane-sum bound gives 1/(1-a) <= chi/H(0) <= 2/(1-a) - 1, so chi <= 2 chi_0 alone controls the correlation length, and the two-slab argument is gone. The constant improves from c_3 >= 3.2e-14 to c_3 >= 3.6e-8, and c_2 >= 3.2e-6.
- 2026-12-31 09:33. Other points: Remark 5.6 on the limsup form, the larger conditional number of #10056 moved to the top of the README, the second-moment length of #8921 named in Corollary 5.4, full arguments in Lemma 4.0 and remark (d) of Section 4, the model of block B1 named. verify.py adapted to the new constants, with a test of (4.3) and a new negative control. It no longer prints its running time, so check_output.txt is reproduced exactly. All five claims pass. Public issue and Zenodo search repeated, no overlap.
