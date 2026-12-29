# Log (UTC)

- 2026-12-29 01:14 Start. Read the plan, the problem and the earlier posts on YM-R11. Public issue search: nothing on this failure.
- 2026-12-29 01:17 Found a sum rule for Polyakov loops in one time step and tested it on random finite measures. It gives a linear range of N in b, where the plan had a square root.
- 2026-12-29 01:20 Found that the sum rule and the infrared bound are in Borgs and Seiler (1983), read through the Knowles thesis. Credited. Kept the shorter proof.
- 2026-12-29 01:23 Plaquette route in closed form (temporal gauge mean field and tree set). It decides N = 8 at b = 10 without the Gaussian trial of the plan.
- 2026-12-29 01:24 Dead ends: a first mean field bound without gauge fixing was too weak (1-u <= 0.2012). An attempt to sharpen the sum rule constant on the sphere gave nothing usable. N = 16 at b = 10 is out of reach of both routes, because the constant ((1.2)^16-1)/8 is about 2.19.
- 2026-12-29 01:26 Simulations on 2^4 to 16^4. All bounds respected.
- 2026-12-29 01:29 Read Bhattacharjee et al. (Theorem 13) and Remondiere (Corollary 8.7). Both prove closing or failure at fixed size, with a much smaller range or without constants.
- 2026-12-29 01:32 Checker written. First run failed claim 6 because a printed digit was rounded inward. Corrected to 0.0679 and 0.0891.
- 2026-12-29 01:33 Thermodynamic integration for Q_2(5): log Q = -111.5, consistent with claim 3.
- 2026-12-29 01:36 Constants recomputed at 50 digits with separate code. Issue search and web search repeated, no result on the exact claim.
- 2026-12-29 01:39 The checker now rounds printed digits outward and tests every digit printed in the proof. This caught 2.4929, corrected to 2.4930. Final run passes.
- 2026-12-29 02:00 Revision after an internal review. The claims were renumbered. The sum rule is no longer a numbered claim. It is Lemma 2, with a written proof and a separate test line in the checker. The former claims 2 to 6 are now claims 1 to 5. Entries above use the old numbers.
- 2026-12-29 02:00 Read the paper of Borgs and Seiler itself. Correction: the earlier text said that their constant is the same as ours. That was wrong. For SU(2) theirs has 1+4/b and ours has 1+2/b (equal bounds only for one layer, from their separate one layer argument). With 1+4/b the computation at N = 8, b = 10 gives nothing. The checker now shows this. No theorem changed.
- 2026-12-29 02:00 Added credit for the variational step (Horsch and von der Linden, Koma and Tasaki, read in the second paper). Tomboulis and Yaffe (1985): only the abstract could be opened.
- 2026-12-29 02:00 Comparison with Theorem 7.59 completed (it also covers tori with any third side). Added the cap 0.0891 for sides of at least 4, and the remark that Q_8 <= 0.8948 is far from sharp.
- 2026-12-29 02:00 Bessel self-test extended to arguments up to 500. The largest argument used is 476.401, and the checker now tests that it lies in the tested range. With the old range 400 this test fails, as it should. Final run passes with exit code 0. Public issue search repeated, no new result on the claim.
