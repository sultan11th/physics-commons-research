## 2026-12-18T04:26:14Z Step 1: read inputs
- problem.json, proposal_issue.md, lessons.md read. related_issues.json and accepted_results.json are empty lists.
- Bar from problem entry: TOTAL_LEN 1849 at eps<=1e-8 (L2), 2354 at eps<=1e-10 (L3). Per-target improvements also count.

## 2026-12-18T04:30:11Z Step 2: materials repo and KBS paper
- Downloaded pinned repo tarball to dl/repo (data only, not executed). Read check.py, SPEC.md, README.md, src/kbs.py (decomposition part).
- Metric in SPEC/check.py: eps = sqrt(1 - |Tr(Ub^dag Ut)|/2). This is the square root of the KBS distance d = 1 - |tr|/2. So eps<=1e-8 means d<=1e-16 in KBS terms.
- General targets (H, R_phi, Ry_pi_4, H_T, U_euler) are compiled in src/kbs.py as Rz(a) F Rz(b) F Rz(g), three separate KBS rotations at eps/3.5 each. This explains lengths ~3x101.
- KBS paper (arXiv:1310.4150) text extracted with ghostscript. Lemma 2 gives the 3-rotation reduction. Sec. VI: brute force database of optimal circuits up to 25 gates, count of optimal circuits scales as 10^(0.275x+0.592), i.e. growth about 1.88 per gate, not 3.
## 2026-12-18T04:33:26Z Step 3: literature check
- Web search for newer Fibonacci compilation work (2023 to 2026). Found nothing that compiles general targets at 1e-8 below the 3-rotation route. arXiv:2501.01746 (GA-enhanced Solovay-Kitaev) reaches distance 5.9e-7 only. No earlier Commons issue (related_issues.json empty).
- KBS text: the distance (eq. 21) is the square root form, the same as the SPEC metric. Fig. 17 fits for mean sigma count: 14.89x+11.54 (Rz, U-RZ-BIG) and 14.91x+11.87 (X-HIGH), x=log10(1/eps). At eps=1e-8 this is about 131 gates. The proposer's 101 (T) is already below the KBS mean.
- KBS Sec. VII (conclusions) names multi-qubit compilation as future work. No sentence found that states single-qubit braid-length optimality at fixed precision as open.
## 2026-12-18T04:33:26Z Step 4: growth check (work/growth.py, float dedup at 1e-9, triage only)
- BFS over s1^{+-1}, s2^{+-1} to length 17: distinct PSU(2) elements per length grow by ratio 1.8832. Cumulative count at L=17 is 395968. Matches the KBS fit 10^0.275 = 1.884.
- Consequences (estimates, not proofs): generic optimal length at eps=1e-8 is about 84. MITM 30+30 needs about 1.5e9 elements per side, so a certified lower bound near 61 to 65 per target is cheap. Two-parameter MITM (match C^{-1}z to U^{-1}z within 1.4e-8) needs about 4e8 elements per side and gives C of length about 56.
## 2026-12-18T04:33:26Z Step 5: submission data check (read JSON only)
- Word lengths from the pinned submissions: L1 has Rz_pi_3=98 and U_euler=304, shorter than the L2 values (101, 310) quoted as the per-target upper bounds. Not independently verified (their checker was not run).
## 2026-12-18T04:34:50Z Step 6: wrote plan.md (ATTEMPT, odds 55, record, heavy) and out/sources.md
## 2026-12-18T04:40:40Z Worker step 1: read plan.md, all input files, repo SPEC.md, src/kbs.py, src/zomega.py (read only)
- Conventions taken from SPEC: omega = e^{i pi/5}, basis (1, w, w^2, w^3), M = [[a, b sqrt(tau)],[c sqrt(tau), d]], U = zeta20^{exp_sum} M.
- Proposer pipeline: LLL candidate u, prime norm, greedy exact synthesis with moves s2^{+-1} s1^m. I write my own code (out/src) and do not run theirs.
## 2026-12-18T04:49:16Z Worker step 2: own code and first search
- out/src/fib.py (exact Z[omega]) reproduces the proposer's README eps for all 8 L2 words and confirms L1 words Rz_pi_3 = 98 (7.656e-9) and U_euler = 304 (4.521e-9). Needed 150 digits for long words (50 digits lost precision).
- out/src/kbs.py (own KBS: integer LLL, box CVP, prime norm, LLL norm solver, greedy/beam exact synthesis): T at 1e-8 gives 103 with beam 8 (eps 8.3728e-9, same as proposer's T). X (anti-diagonal mode) gives 124, and 116 after out/src/peep.py exact peephole (table to length 12).
- out/src/mitm.c depth 28 (418361770 distinct elements, float dedup) with delta 3e-8: only R_phi (3 distinct points) and H_T (2) matched. Reason: pairs (A g, g^-1 B) give the same C, so distinct products are far fewer than N^2.
- New run mitm3.c: depth 29 table, B up to 28, 7 left factors g (U = g Rz(alpha) C), plus a 1-D search for the 1e-10 tier (U = Rz(a) C1 Rz(b) C2, |C1_00| = |(U C2^-1)_00| within 3e-11, C1 length <= 27, C2 length <= 8).
## 2026-12-18T04:53:12Z Worker step 3: first records
- From depth-28 matches (combine.py: U = Rz(alpha) C, own KBS at 0.999e-8 - eps_C, peephole): R_phi 143 (eps 7.36e-9), H_T 135 (3.64e-9). Bars 288 and 308.
- Direct own KBS + peephole at 1e-8: T 93, Rz_pi_3 95, X 116 (bars 101, 98, 118).
- Direct at 1e-10: T 118, X 146 (needed wider r_mults and box 4 for the anti-diagonal case, the first try found no candidate), Rz_pi_3 114 (ties the bar 114, retry with 600 candidates running).
- Dead end noted: X through the MITM form would cost about 165, so X stays with the one-step anti-diagonal form.
## 2026-12-18T04:55:51Z Worker step 4: depth-29 run
- BFS depth 29: 787860408 distinct elements (float dedup). 1-D search (C1 <= 27, C2 <= 8, eta 3e-11) gave 0 matches. Cause: |C_00| is invariant under left and right multiplication by s1 powers, so distinct values are about 30 times fewer than elements. Rerun planned with C1 <= 28, C2 <= 14, eta 4e-11.
- Rz_pi_3 at 1e-10 with 600 candidates: still 114 (tie with the bar, not an improvement).
## 2026-12-18T05:01:44Z Worker step 5: 1e-8 tier complete
- Depth-29 run: 2114 matches (H 96, R_phi 181, Ry_pi_4 600, H_T 1038, U_euler 199) with delta <= 2.7e-8 over 7 left factors g.
- combine.py (8 candidates per target): H 144, R_phi 143, Ry_pi_4 140, H_T 127, U_euler 129. With T 93, X 116, Rz_pi_3 95: TOTAL_LEN 987, MAX_LEN 144. verify.py certifies all 8 (max eps_upper 8.372794e-09).
- Wider pass (30 distinct matches per target) running. 1-D rerun for 1e-10 (C1 <= 28, C2 <= 14) running.
## 2026-12-18T05:08:31Z Worker step 6: 1e-10 tier and final words
- 1-D rerun (C1 <= 28, C2 <= 14, eta <= 4e-11): 5640 matches (H 1232, R_phi 872, Ry_pi_4 48, H_T 2136, U_euler 1352), 1 to 7 distinct geometric matches per target after dedup by eps_C.
- combine2.py (two own KBS rotations at (0.999e-10 - eps_C)/2 each, peephole): H 266, R_phi 270, Ry_pi_4 278, H_T 269, U_euler 256. Direct: T 118, X 146, Rz_pi_3 114.
- Wider 1e-8 pass (150 KBS candidates per match): R_phi 143 -> 139. Others unchanged.
- Deeper peephole (table to length 14, windows to 26, src/repeep.py): Rz_pi_3 at 1e-10 114 -> 112. All other words unchanged.
- verify.py: all 5 claims PASS, exit 0. Also passes at 80 digits (the proposer's checker precision). Max integer coefficient 38 digits.
- Wrote submission_eps1e-8.json and submission_eps1e-10.json in the proposer's check.py input format (not run with their checker, by the folder rules).
## 2026-12-18T05:09:57Z Worker step 7: prior-work check and deliverables
- Prior-work check: related_issues.json and accepted_results.json are empty. One fresh web search (Fibonacci braid compilation of general unitaries with fewer than three rotations) found only arXiv:1310.4150 and its patent version. Nothing public gives these words or totals.
- Rz_pi_3 at 1e-10 with 400 candidates and box 4 (depth-12 peephole) still gave 114. The depth-14 peephole word (112) is kept.
- Wrote README.md, proof.md, result.json (CANDIDATE, improvement of the published record), submission files, updated sources.md. Final check_output.txt: CLAIM 1..5 PASS, exit 0.
- Removed compiled binaries and the unused mitm2.c from src/. runs/ is 0.8 MB.
## 2026-12-18T05:22:51Z Revision stage: fixes for every item in review.md
- Read review.md (verdict CANDIDATE, 6 minor problems, none fatal). Fixed each item as follows.
- Item 1 (overclaim of "half" at 1e-10). README title and result bullets, proof.md section 7 and result.json now say: about half at 1e-8 (total 983 against 1849, about 47 percent shorter, general targets 51 to 59 percent shorter) and about 27 percent shorter at 1e-10 (total 1715 against 2354, general targets 29 to 35 percent shorter). Percentages computed from the lengths and rounded outward.
- Item 2 (rounding direction). verify.py now rounds each printed eps upper bound upward to 7 significant digits with exact rational arithmetic (function fmt_up, with built-in asserts, for example 8.3727943e-9 prints as 8.372795e-09). check_output.txt, the README, the proof.md table and result.json use these values. The older round-to-nearest value 8.372794e-09 in the step 5 entry above is kept as history.
- Item 3 (60-digit cast in certify). verify.py now converts the upper end of the 160-digit interval exactly to a fraction (mpmath.libmp.to_rational) and compares it with the tolerance as a Fraction. No rounding enters the decision. proof.md Lemma 2 describes this.
- Added a negative control to CLAIM 5: the T word at the tighter tolerance 8.3e-9 (its bound is 8.372795e-09) must be rejected. It is.
- Item 4 (X at 1e-8). Wrote src/same_element.py, an exact PSU(2) identity test against baseline, L1, L2 and L3 (key: smallest of omega^k M). Output runs/same_element.txt. Result: X at 1e-8 (116) is the same element as the L1 and L2 X word (118). Every other word is a different element. Extra checks: T at both tiers shares the proposer's top-left entry up to a root of unity (same KBS candidate, different element). X at 1e-10 is a different element (diagonal entries about 1.0584e-10 in absolute value, differing by about 7e-18), yet its error agrees with the L3 X word to at least 20 digits (7.4840716455042119548e-11 at 150 digits). I did not analyse why. All of this is stated in README, proof.md section 6 and result.json notes.
- Item 5 (path). README "Reproduce" no longer says cd out, and the verify.py docstring says to run it from inside the submission folder.
- Item 6 (Fig. 17 label). Rendered page 17 of the arXiv:1310.4150 PDF with ghostscript (dl/fig17/page17.png) and read the panels: U-RZ-BIG 14.89x+11.54 (top left), U-RZX-BIG 14.90x+11.93 (top right), RZ-HIGH 14.91x+11.22 (bottom left), X-HIGH 14.91x+11.87 (bottom right). The original label (14.91x+11.87 for X-HIGH) was correct. The text extraction places the labels out of order, which explains the reviewer's reading. sources.md and result.json now list all four panels.
- Reran the checker: python3 -I verify.py, all 5 claims PASS, exit 0, wall 0.16 s, saved as check_output.txt. A temporary copy set to 80 digits also passes with exit 0 (same printed bounds, largest 8.372795e-09 and 7.484072e-11). No word changed. TOTAL_LEN stays 983 and 1715.
- Rechecked all prose files for semicolons (none) and for stale values and wording.
## 2026-12-18T05:23:36Z Revision stage: fresh prior-work check
- One fresh web search (Fibonacci braid words at eps 1e-10, meet-in-the-middle, fewer than three rotations). Opened the only new hit that could matter, a September 2026 slide deck on ncatlab (saved as data in dl/ncat). It is about two-qubit entangling gates and gives no single-qubit words for these targets. Nothing public gives these words or totals. Verdict stays CANDIDATE. Added the deck to sources.md and result.json.
## 2026-12-18T05:24:40Z Review 2: competing issue 2715
- review.md was replaced by a second review. It reports issue 2715 (created 2026-12-18T05:17:54Z, text now in input/related_issues.json). Its lengths: 1e-8 (229, 91, 110, 93, 233, 241, 239, 250), total 1486, max 250. 1e-10 (301, 116, 144, 110, 290, 290, 305, 297), total 1853, max 305.
- Consequence: the claim "every word is strictly shorter than the best public word" became false for T, X and Rz_pi_3 at both tiers (2715 shorter by 2 to 6). The general targets and both totals and maxima were still shorter.
- I read only the issue text in input/related_issues.json. I did not open its repository, words, code or proof. Nothing from it was used except the published lengths, for comparison.
## 2026-12-18T05:28:09Z Symmetries on the existing words (run before this time, no separate date -u call)
- Wrote src/sym.py (Lemma 5 in proof.md: reversal gives the transpose, conjugation by s1^m for diagonal targets, s1^m W s1^m and inversion for X, all error-preserving), followed by the exact peephole (table 12). Result on the old words: only X at 1e-10 improved, 146 -> 144 (ties 2715). Others unchanged.
## 2026-12-18T05:28:09Z Wider KBS candidate search, wave 1 (48 processes)
- src/single_search.py: one job per (target, tier, r multiplier, phase parity k), box 4, all prime-norm candidates, exact synthesis with beams 1, 8, 32, then src/sym.py. 108 jobs, r = 1 to 16.
- Results: T 1e-8 90 (below 2715's 91), T 1e-10 113 (below 116), Rz_pi_3 1e-8 94 (2715 has 93), Rz_pi_3 1e-10 113 (my old word 112 stays better), X 1e-8 114 (2715 has 110). X at both tiers found no candidate for r <= 16 (the anti-diagonal case needs larger r).
## 2026-12-18T05:30:13Z Wave 2 (40 processes)
- Box 6 and 8 for T and Rz_pi_3 (r = 4 to 64), box 5 and 7 for X (r = 32 to 1024). More candidates (up to about 470 per job) gave no shorter T or Rz_pi_3 words. The best lengths saturate at small r.
- X 1e-8: best 112 and 113 from r = 32 and 64. X 1e-10: no candidate at all for box 5 or 7 up to r = 1024 (dead end in the time available).
- Stopped my own T workers by process id at 05:36 to free slots for the X jobs.
## 2026-12-18T05:33:34Z Deeper peephole on collected words
- src/single_final.py (symmetries plus table 14, windows 26) on the 12 shortest words per target and tier: T 1e-10 117 -> 115 for one candidate, but the 113 word stays best. No other change.
- src/merge_single.py merged the shorter words into words.json and both submission files (backup of the old set in runs/words_before_review2.json): T 93 -> 90 and 118 -> 113, X 116 -> 114 and 146 -> 144, Rz_pi_3 1e-8 95 -> 94.
## 2026-12-18T05:39:24Z Stop-loss on X and Rz_pi_3
- X 1e-8 saturated at 112 to 113 across r = 32 to 1024. Stopped all my remaining search workers and the xargs parents by process id. src/single_final.py on the collected X words gave 111 (eps 4.398993e-09), still one letter above issue 2715 (110). Rz_pi_3 stays at 94 and 112, above 93 and 110. X 1e-10 stays at 144, a tie with issue 2715.
## 2026-12-18T05:41:34Z Second review: deliverables and checker
- Final words: 1e-8 (144, 90, 111, 94, 139, 140, 127, 129), TOTAL 974, MAX 144. 1e-10 (266, 113, 144, 112, 270, 278, 269, 256), TOTAL 1708, MAX 278.
- verify.py now carries both comparison sets (proposer and issue 2715), prints per word whether it is shorter than every public word, and checks: CLAIM 1 general targets at 1e-8 below every public word, CLAIM 2 totals below 1486 and 250, CLAIM 3 all single-rotation words below the proposer and the beat set equal to exactly T at both tiers, CLAIM 4 the 1e-10 tier against 1853 and 305, CLAIM 5 negative controls (the T control now uses tolerance 4.8e-9 because the new T word has bound 4.812310e-09, and a new control rejects X at 1e-8 as shorter than issue 2715).
- python3 -I verify.py: all 5 claims PASS, exit 0, 0.16 s, saved as check_output.txt. An 80-digit copy also passes. Largest coefficient still 38 digits.
- src/same_element.py rerun: none of the 16 words equals a proposer word as a PSU(2) element.
- README.md, proof.md (new Lemma 5, new sections 6 and 7), result.json (title, builds_on, result, notes, checker_note, sources), sources.md (item 9) updated. 12 of 16 words beat every public word, 4 do not (X and Rz_pi_3 at both tiers, numbers stated everywhere). runs/ is 1.8 MB.
- Verdict stays CANDIDATE: totals and maxima at both tiers and 12 of 16 per-target lengths are below every public result, including issue 2715.
