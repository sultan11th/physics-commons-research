# Log

- 2026-12-25T19:06:42Z Started. Read the problem entry, the proposal and its single automatic comment. No earlier solution is recorded.
- Between 19:06Z and 19:08Z Derived a Pfaffian formula from the GL_n decomposition of the graph coordinate ring. The first run failed
  for n >= 4 because of a sign error in the Pfaffian elimination code. After the fix it gives 13, 98, 2572, 318118 for n = 4 to 7.
- Same period. Brute-force ranks of the graded pieces agreed with the predicted dimensions in all ten cases tested (n = 4, 5, 6).
- 2026-12-25T19:08:32Z Grassmannian control finished: agrees with the proved Gr(2,N) values for N = 4 to 9 and with 250 for Gr(3,6).
- Four public web searches found no formula for the spinor case. The closest method is in arXiv:2610.40891.
- 2026-12-25T19:10:34Z Wrote the plan. Decision: attempt.
- 2026-12-25T19:10:43Z The control value 2883 for Gr(3,7) also matches a published table (arXiv:2308.05258).
- 2026-12-25T22:23:21Z Prior-work search finished. No public formula for the spinor case was found. The 2026 thesis of Sverrisdottir still leaves the question open. Closest earlier integral: arXiv:1308.0582, Theorem 6.3. The general degree formula for spherical varieties must also be cited.
- 2026-12-25T22:23:27Z Main session started. No public solution existed at this time.
- Between 22:23Z and 22:30Z Wrote the checker: graph ring ranks, term by term integral, point counts of random linear sections, direct solution of the CC equations for n = 4. All agree with the formula. One crash (a case with only linear equations) was fixed.
- Same period. A fresh web search found the repository github.com/CXY-one/cc-truncation-geometry. It has the determinant for all minors of a general matrix by the same route, public since 15 December 2026. A planned second theorem on Grassmannians was dropped for this reason. The repository has nothing on the spinor case.
- Same period. Noted that the first six bidegrees agree for n >= 4 and proved it (Theorem 5).
- The proposal thread shows that the problem was accepted as PC-90886 at 2026-12-25T20:56:51Z. The public issue search shows 0 issues under both numbers.
- About 22:33Z The point count for n = 6 was slow. The elimination was changed so that it does not treat the same rows twice.
- 2026-12-25T22:35Z Proof written in full. A run of the first version of the checker (8 minutes) also counted c_{6,8} = 164, as predicted. This case is not in the final program because it is slow.
- 2026-12-25T22:38Z The elimination change of 22:33Z made one case slower. It was corrected (rows are kept fully reduced). The case n = 6, k = 9 went from 262 to 26 seconds with the same count.
- 2026-12-25T22:41Z Final run of the checker: all claims pass in 127 seconds, exit code 0. A separate run counts c_{6,8} = 164. The public issue search still shows 0 issues under both numbers.
- 2026-12-25T22:42:53Z Session resumed. Added src/ccdeg_spinor.py, a standalone evaluator of the formula (it reproduces 2, 4, 13, 98, 2572, 318118, 226743809). Lemma 2.3 now uses a monotonicity argument instead of continuity, and the case a = 0 of (1) is covered separately. The public issue search still shows 0 issues.
- 2026-12-25T22:43:08Z Final web search for prior work on the exact claim: nothing new. One result gives degree 12 for the spinor variety in P^15, which agrees with c_{5,0} = 12.
- 2026-12-25T23:07Z Review fixes. The problem number is now given with its source (a comment in proposal thread 7725 at 2026-12-25T20:56:51Z says accepted as PC-90886). The CXY-one repository is described as public by 15 December 2026.
- 2026-12-25T23:07Z Proof: Section 2.1 now cites Huh (arXiv:1008.4749, Remark 4) and Cid-Ruiz (arXiv:2001.00547, Definition 5.2) for the bigraded Hilbert polynomial. Section 1.5 now proves the weight bound and the containment of shapes from the bialternant formula, instead of citing Pieri and Littlewood-Richardson. Section 5.1 now proves in full the chart fact, the reflection by pure spinors, the rank of skew matrices and the dimension count. Section 4 notes the source space P^m used here against P^{C(n,2)-1} in arXiv:2505.17276.
- 2026-12-25T23:07Z README now says what each check line tests and how the answer is formed (one Pfaffian of size 2 floor(n/2), the matching sum is not the polynomial-time route, no product formula). The checker now counts c_{6,k} for k = 8 to 15 in its default run.
- 2026-12-25T23:07Z Full run of the checker: all claims pass in 244 seconds, exit code 0, c_{6,8} = 164 counted. Public issue search: 0 issues under PC-90886, no new comments in thread 7725. A fresh web search found nothing beyond the sources already cited.
