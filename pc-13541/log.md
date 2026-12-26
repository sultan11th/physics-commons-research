Fri Dec 25 19:32:34 UTC 2026
- Read the problem entry and the posing paper arXiv:1906.00448 (Sec. IV.3). Start numerical probe with own interior point solver.
Fri Dec 25 19:33:57 UTC 2026
- Global search, 1500 random starts, BFGS on the SDP value. Only two local minimum values found: 0.6812714328 (1332 starts, proposed pair up to equivalence) and 0.6830127 (168 starts, unbiased bases). No counterexample.
Fri Dec 25 19:34:47 UTC 2026
- Local analysis at the proposed pair: gradient zero, Hessian positive on the 4 essential directions, strict complementarity of ranks. Sampling estimate of a floating point branch and bound: about 4.5 million cells without symmetry.
Fri Dec 25 19:36:19 UTC 2026
- Near the optimum the gap in R=1/eta-1 is at least 0.0339 r^2 in 400 random directions for each radius up to 0.3. Symmetry reduced domain: about 2e5 cells estimated from 2500 samples, none unresolved.
Fri Dec 25 19:36:50 UTC 2026
- High precision refinement of the optimality system (residual 1e-56). The value agrees to 38 digits with a root of 52x^4+43x^3-41x^2-7x-1. Equivalent form R=1/eta-1: R^4+11R^3+68R^2+64R-46=0. Not yet proved.
- Fri Dec 25 19:37:54 UTC 2026. Explicit quadratic family of parent measurements tested near the optimum. The bound stays below the optimum value of R at radii 0.01 to 0.1 and fails at 0.15.
- Four web searches found no later proof or refutation of the conjecture.
- Decision: attempt a computer-assisted proof (exact optimum, local ball, box cover).
Fri Dec 25 23:32:07 UTC 2026
- Prior-work search on the qutrit conjecture. Read the relevant parts of arXiv:1906.00448, 2509.10381, 2609.20728, 2110.10646, 2112.07582, 2512.17706, 2612.36545, 2612.34682 and 2507.20600. Searched the web, Zenodo, GitHub and the public issues. No proof or refutation for the probabilistic measure was found.
- Closest earlier result: github.com/mxym/math pull request 111 proves the sibling conjecture for jointly measurable noise. It states that the probabilistic case is not a consequence.
- Dead end: the ordering eta_d <= eta_p <= eta_jm <= eta_g gives no shortcut. A universal bound on eta_d is at most 0.6602, which is below 0.6813.
Sat Dec 26 06:21 UTC 2026
- Start of the proof session. Public issue search: no issue on this problem.
- Dead end: smooth Taylor families of parent measurements built from the central path on every box. Sampling predicts more than a million boxes.
- Interpolation between box corners in a frame that splits the rotation between the two measurements. Sampling predicts a few thousand boxes. A first floating point cover closed with 4646 leaves outside a neighbourhood of radius 0.15.
- Closed form of the primal and dual optimum found by symmetry.
- Degree 4 polynomial family of parents near the optimum. It certifies radius 0.06.
Sat Dec 26 06:39 UTC 2026
- Tree for the final checker made: 8694 leaves, 888 skipped boxes, 232 boxes in the neighbourhood.
Sat Dec 26 06:43 UTC 2026
- First full run of the checker. Claim 2 failed because the required constant for the first order equation was set too high (0.1, true value 0.0176). The proof needs only 0.01. Corrected.
- Own audit: the additive corner bound did not use the rounded-up curvature weights (relative size 10^-6). Corrected. The minimum margin for a leaf was set to 10^-7.
Sat Dec 26 06:47 UTC 2026
- Full run: all claims pass, 2 min 16 s on one core. Independent floating point test with a different solver: no value below the pair.
- Web searches repeated. Nothing on the exact claim.
Sat Dec 26 07:03 UTC 2026
- Revision after a report that found no fatal problem and six minor ones. Public issue search: no issue on this problem.
- Leaf margins: recomputed with accurately solved corner programs. The smallest is 8.8*10^-6. The text now says that margins are small by construction and that the checker stops at 10^-7.
- Added the corollary for all projective measurements on C^3 (coarse-graining), with proof.
- Opened arXiv:1312.3499 and added it as the origin of the quantity.
- Digits: truncated digits are now marked, and R* < 0.46784372985 is given as the upward rounded value.
- Section 6: the change of the coefficients of Z and Pi is derived step by step.
- The argument for skipped boxes is now Lemma 7 with a full proof, and the first order correction is Lemma 8 with a full proof. Both have a numerical test in claim 5.
- The new test of Lemma 8 first stopped at a residual of 1.1*10^-26, just above its limit of 10^-26, because one intermediate vector was rounded to 2^-90. It now uses 2^-130. The limit was not changed. The proof does not depend on this test.
Sat Dec 26 07:10 UTC 2026
- Final full run after the revision: all six claims pass, exit code 0, about 2 min 17 s on one core. The tree and the bound functions are unchanged. Only tests, output texts and documents changed.
- Public issue search repeated: no issue on this problem.
