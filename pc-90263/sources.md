# Sources opened during triage

1. Problem materials, pinned commit
   https://github.com/radiatus-generis/fibonacci-anyon-braid-compiler/tree/daffeeb4633388415d57e41609d04767b503e2d6
   (downloaded as https://codeload.github.com/radiatus-generis/fibonacci-anyon-braid-compiler/tar.gz/daffeeb4633388415d57e41609d04767b503e2d6 into dl/repo, read only, nothing executed)
   - SPEC.md: generator codes 0..3, sigma1 = diag(e^{-4 pi i/5}, e^{3 pi i/5}), sigma2 = F sigma1 F, normalization by zeta_20^{exp_sum}, metric eps = sqrt(1 - |Tr(Ub^dag Ut)|/2), target formulas.
   - check.py: rejects unreduced words, exact Z[zeta_10] evaluation, 80-digit interval bound, default limit 1e-8.
   - src/kbs.py, compile_target_kbs and decompose_su2_f: general targets are compiled as Rz(a) F Rz(b) F Rz(g), three KBS rotations at eps/3.5 each, F realized as the braid [0,2,0].
   - submissions/*.json (lengths only): L1 has Rz_pi_3 = 98 and U_euler = 304. L2 has Rz_pi_3 = 101 and U_euler = 310. TOTAL L2 = 1849, L3 = 2354.

2. V. Kliuchnikov, A. Bocharov, K. M. Svore, Asymptotically Optimal Topological Quantum Compiling, arXiv:1310.4150 (PRL 112, 140504)
   https://arxiv.org/abs/1310.4150 and https://arxiv.org/pdf/1310.4150 (text extracted with ghostscript)
   - Lemma 2: any unitary with nonzero upper-left entry is e^{i delta} Rz(a) F Rz(b) F Rz(g), otherwise e^{i delta} Rz(phi) X.
   - Eq. (21): global-phase-invariant distance with a square root, same as the SPEC metric.
   - Fig. 17 fits for the mean number of sigma gates, x = log10(1/eps). The text extraction loses the panel layout, so in the revision stage I rendered page 17 of the PDF to an image (dl/fig17/page17.png, ghostscript) and read the four panels directly: top-left U-RZ-BIG 14.89x+11.54, top-right U-RZX-BIG 14.90x+11.93, bottom-left RZ-HIGH 14.91x+11.22, bottom-right X-HIGH 14.91x+11.87. So 14.91x+11.87 belongs to X-HIGH, as first recorded. About 131 gates at eps = 1e-8 from the U-RZ-BIG fit.
   - Sec. VI and Fig. 19b: brute-force database of optimal circuits up to 25 gates. Count of distinct unitaries with optimal length x fits 10^(0.275x+0.592).
   - Sec. VII: future work named is multi-qubit compilation. No statement found that single-qubit braid-length optimality is open.

3. V. Kliuchnikov, A. Bocharov, M. Roetteler, J. Yard, A Framework for Approximating Qubit Unitaries, arXiv:1510.03888
   https://arxiv.org/abs/1510.03888 (abstract only)
   - Framework for gate sets from totally definite quaternion algebras. Abstract names Clifford+T, V-basis and Clifford+pi/12. Fibonacci is not named in the abstract.

4. Genetic algorithm enhanced Solovay-Kitaev algorithm for quantum compiling of Fibonacci anyons, arXiv:2501.01746
   https://arxiv.org/abs/2501.01746 (abstract only)
   - Reports gate distance 5.9e-7 for its braidwords. Far weaker than eps = 1e-8, so it does not move the bar.

## Added by the worker stage

5. Problem materials, pinned commit (same as item 1), files read again in this stage (read only, nothing executed):
   - SPEC.md sections 2 to 4 (generator matrices, normalization, metric, closed-form targets). My checker is written from these formulas.
   - src/kbs.py and src/zomega.py: the proposer's pipeline structure (weighted 4D LLL for the candidate u, prime norm p = 1 mod 10, LLL in the ideal (p, w - r) for the norm equation, greedy exact synthesis with moves s2^{+-1} s1^m, peephole). I wrote my own code for each step and did not run theirs.
   - targets.json: copied as data to out/runs/targets_pinned.json. verify.py compares it with the closed forms (agreement to better than 1e-45).
   - submissions/challenger_l1.json and challenger_l2.json: evaluated with my own exact code (out/src/check_sub.py). All README eps values reproduce. L1 has Rz_pi_3 = 98 (eps 7.656413e-09) and U_euler = 304 (eps 4.520864e-09), shorter than the L2 values in the problem statement.
   - submissions/challenger_l3.json (lengths in its stats block): 1e-10 bars (392, 124, 154, 114, 388, 396, 396, 390).
   - Revision stage: baseline.json and challenger_l1/l2/l3.json words were compared with mine as exact PSU(2) elements (out/src/same_element.py, result in out/runs/same_element.txt). The L3 T and X words were also evaluated at 150 digits with out/src/check_sub.py (T eps 6.873721e-11, X eps 7.484072e-11, rounded to nearest).

6. Web search (one query, 2026-12-18) for Fibonacci braid compilation of general unitaries with fewer than three rotations. Results pointed again to arXiv:1310.4150 and its patent version. No result list entry claimed words for these targets at eps <= 1e-8 or 1e-10. Pages not opened are not cited.

## Added in the revision stage

7. Fresh web search (2026-12-18) for Fibonacci braid words at eps 1e-10, meet-in-the-middle, and fewer than three rotations. Results again pointed to arXiv:1310.4150 and arXiv:2501.01746 (already listed), and to work on two-qubit gates. No result gave single-qubit words for these targets at eps <= 1e-8 or 1e-10.
8. J. Marecek, slides "Topological Quantum Compilation of Two-Qubit Gates: From exhaustive search over braids to global optimisation" (September 2026)
   https://ncatlab.org/nlab/files/Marecek_CQTS_Sep2026.pdf (downloaded as data into dl/ncat, text extracted)
   - Covers two-qubit entangling gates with six Fibonacci anyons (Burke et al., Phys. Rev. A 110, 052616, and Ryt et al., IEEE Trans. Quantum Eng. 7, 3104212). Its word tables reach errors near 7.8e-9 for two-qubit targets with words of 30 to 39 letters. It does not give single-qubit words for the 8 targets of this problem, so it does not move the bar.

## Added after the second review

9. Issue 2715 on this problem (independent concurrent solution, created 2026-12-18T05:17:54Z), as stored in input/related_issues.json.
   - Read the issue text only: lengths at 1e-8 (229, 91, 110, 93, 233, 241, 239, 250), total 1486, max 250, and at 1e-10 (301, 116, 144, 110, 290, 290, 305, 297), total 1853, max 305. Its method summary mentions target symmetries and an exact prefix search.
   - I did not open its linked repository, words, proof or trace, and I did not use any of its words or code. The lengths are used in verify.py only as comparison bars.
