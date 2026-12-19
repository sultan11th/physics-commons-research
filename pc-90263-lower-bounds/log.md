# Log PC-90263 triage

- 2026-12-19T17:41:34Z Read input/problem.json, proposal_issue.md, related_index.md (no earlier issues), accepted_results.json (empty). Bar is the proposer's own KBS pipeline: TOTAL_LEN 1849 at 1e-8, 2354 at 1e-10.
- 2026-12-19T17:53:58Z (logged now, step done about 17:38) Opened arXiv:1310.4150 via the paper cache. Sec. VI: NTA cost fits 14.89x+11.54 (Rz), 14.90x+11.93 (RzX). Fig. 19(b): distinct unitaries with optimal cost x grow as 10^(0.28x+0.59).
- 2026-12-19T17:53:58Z (step about 17:41) Opened arXiv:1510.03888 abstract and Table 1. Fibonacci row (ref 40 = KBS) covers targets e^{iZphi}, e^{iXphi} only. The framework is for totally definite quaternion algebras, so it does not cover Fibonacci.
- 2026-12-19T17:53:58Z (step about 17:43) Downloaded check.py, targets.json, src/gates.py, src/zomega.py, README.md, SHA256SUMS of the pinned repo into dl/repo (data, not run). Read conventions: ids 0..3 = s1, s1^-1, s2, s2^-1, error sqrt(1-|tr|/2), 80-digit iv.
- 2026-12-19T17:53:58Z (step about 17:44) One web search for newer Fibonacci compilation work. Found 2501.01746 (GA-enhanced SK, short braids) and 2008.03542 (13-braid H weave). Nothing at 1e-8 shorter than KBS-type output.
- 2026-12-19T17:53:58Z (step about 17:46) GitHub issue search (public API, no login). Found accepted solutions #2715 (1486 / 1853) and #2734 (974 / 1708) on PC-90263, both accepted 2026-12-18. The input related_index.md says none, so the inputs are stale. Bodies saved in dl/gh.
- 2026-12-19T17:53:58Z (step about 17:48) scripts/growth.py: BFS of distinct projective elements to length 20 (float keys). Sphere ratio tends to 1.883 (runs/growth.log). Also s1 s2 s1 = e^{-4 pi i/5} F numerically.
- 2026-12-19T17:53:58Z (step about 17:51) scripts/conjgrowth.py and scripts/bound_table.py: max |u^conj| over words of length L (L<=19) equals 0.765 cosh(r + L d0/2) with r = arccosh(phi), sinh(d0/2) = 1/(2 sqrt(phi)). The displacement bound holds at every L and is tight up to a constant (runs/conjgrowth.log, runs/bound_table.log).
- 2026-12-19T17:53:58Z Decision: ATTEMPT on per-target certified lower bounds (first on this problem). Wrote plan.md, brief.md, out/sources.md.

# Log PC-90263 attempt

- 2026-12-19T18:03:14Z Session start (about 17:56). Read plan.md, brief.md, out/log.md, out/sources.md, state.json, dl/repo/src_gates.py lines 37-110 (target formulas, Rx/Ry/Rz conventions), input/problem.json (lower-bound win criterion text). Main target: per-target lower bounds for 8 targets x 2 tiers.
- 2026-12-19T18:07:06Z Wrote src/lbcore.py (exact Z[omega] grid enumeration via unit rescaling, hashed join with exact recheck). Brute-force cross-check on 3 small windows agrees (runs/test_small.log). Counts match the volume prediction 7.06 eps^2 N^2 within 0.01 percent.
- 2026-12-19T18:07:06Z Scan A (runs/scan_a.jsonl): 1e-10 at L=78 empty for all 8 targets and both phase classes. 1e-8 at L=66 empty for 6 targets, one genuine exact unitary each for H_T (k=0) and U_euler (k=1). Started scan B (L=65,67,68 at 1e-8, L=80 at 1e-10).
- 2026-12-19T18:14:35Z Scan B (runs/scan_b.jsonl): 1e-10 L=80 empty for all 8 targets. 1e-8: only H_T and U_euler have genuine pairs (L=65: H_T 1. L=67: H_T 3, U_euler 2. L=68: H_T 7, U_euler 8). The 6 other targets stay empty through L=68.
- 2026-12-19T18:14:35Z Wrote src/zw.py (exact 4-int Z[omega] matrices, BFS table to length 12, beam synthesis keyed by conjugate displacement of p). src/synth_all.py on all candidates (runs/synth_all.jsonl): H_T word of length 84 with error 4.80e-9, U_euler word of length 85 with error 9.82e-9 (public best 127 and 129). Some candidates have error above 1e-8 (disk product is larger than the joint ball). Started scan C (1e-8, L=70) and a wider beam (width 20000).
- 2026-12-19T18:18:26Z Wide beam (width 20000, runs/synth_wide.jsonl) gives the same lengths as width 3000 (84 for H_T, 85 for U_euler). Scan C so far: X at L=70 has no genuine pair (3.1e8 points per list).
- 2026-12-19T18:18:26Z Assembled verify.py (copies of src/lbcore.py, src/zw.py, src/verify_main.py). Test run at small levels (runs/vtest) passes all 5 claims in 6 s. Chose certified levels L=66 (1e-8) and L=77 (1e-10) to keep verify near 5 minutes on one core. Scan D (1e-10, L=77) empty for all targets. Wrote certificate.json and words.json.
- 2026-12-19T18:25:19Z Scan C at 1e-8, L=70: X and Rz_pi_3 still empty. H 20 pairs, R_phi 24, Ry_pi_4 28, T 20 (k=0 only). Pairs come in symmetry orbits of size 4 to 20, which explains the empty joins up to L=68 for these targets. Synthesis (runs/synth_c.jsonl): best words with error <= 0.99e-8 are R_phi 86, Ry_pi_4 88, H 92 letters. T candidates all have error 1.06e-8 (no word for T).
- 2026-12-19T18:25:19Z Verify run 1 (L=66 and 77, runs/verify_run1.txt): Claim 3 PASS in about 330 s under load average 185 from other users. Added a lattice-volume consistency check, an exact recheck restricted to colliding v chunks, and src/build_verify.py. Small-level test passes.
- 2026-12-19T18:25:19Z Read KBS Sec. III (Gauss complexity bound in the exact-synthesis theorem), the closest earlier ingredient to the displacement lemma. Wrote proof.md.
- 2026-12-19T18:29:37Z Scan C finished: H_T 33 and U_euler 33 exact pairs at L=70. Synthesis (runs/synth_c2.jsonl): U_euler 83 letters (was 85), H_T stays 84. Sped up the enumerator (cached unit powers, float choice of the balancing exponent, sort plus searchsorted join). Counts unchanged. Verify run 1 total 477 s under load 185, all PASS. Wrote final words.json (5 words) and rebuilt verify.py.
- 2026-12-19T18:30:50Z Prior-work check: GitHub public search finds only #2451, #2715, #2734 (dl/gh2/search.json). One web search: arXiv:2610.37552 Lemma 3.2 (Galois-conjugate growth for two-qubit leakage) is the nearest idea, opened and cited. No per-target length lower bound found anywhere. Updated proof.md and README.md with the final words (H 92, R_phi 86, Ry_pi_4 88, H_T 84, U_euler 83). Final verify run started 18:29:37 under load average about 180.
- 2026-12-19T18:37:45Z Final verify run (runs/verify_final.txt): ALL PASS in 439 s under load average about 180. Replaced the semicolon separators in the claim lines by periods, rebuilt verify.py, and started the run that writes check_output.txt. Filled README, proof.md and result.json with the certified word errors.
- 2026-12-19T18:37:57Z Checked dl/repo/src_zomega.py lines 110-131: words are multiplied left to right and exp_sum counts +1 for even ids, the same as verify.py. So the words in words.json follow the checker's convention.
- 2026-12-19T18:45:35Z check_output.txt written: ALL PASS, exit 0, 444 s on one core (runs/verify_time.txt). Docs updated. Verdict CANDIDATE: first per-target lower bounds (67 at 1e-8, 78 at 1e-10, all 8 targets) and five shorter words at 1e-8. Session about 50 minutes.
- 2026-12-19T18:58:36Z Revision stage started. Read review.md: (1) #3917 not cited, X bounds weaker than its claim,
  same rate, (2) run-path label, (3) total should be 972 not 974, (4) Claim 2 lacks an extreme-skew control,
  (5) missing certificate keys were skipped silently.
- 2026-12-19T19:00:37Z Fetched #3917 and a fresh issue search through the public GitHub API (dl/gh3). #3917 claims
  L*_X >= 91 at 1e-8 and >= 115 at 1e-10, X only. Search shows only #2451, #2715, #2734, #3917.
- 2026-12-19T19:05:35Z Added a second, independent enumerator to src/verify_main.py (basis 1, omega^3, exact integer
  fixed point at scale 2^200, bit-length balancing). Test (runs/test_second.log, 9 s): H a-list 1e-8 L=66 primary
  14427943 vs second 14427941 in 6469 rows, H c-list 1e-10 L=78 14370422 vs 14370420 in 6455 rows, no row short.
  Point sets equal on the H a-list 1e-10 L=70 (31041 points). Negative control (radius +0.1 percent) fails as it must.
  check_tier now fails on a missing certificate entry. Run-path labels fixed in src/build_verify.py and
  src/verify_main.py. Rebuilt verify.py and started the full run (pid 3858429).
- 2026-12-19T19:07:46Z Opened the #3917 materials README at commit 3b50138e (dl/gh4, data only). Sec. 2 uses the
  embedding v -> v^3 into SU(1,1) with per-generator norm sqrt(1 + 1/(4 phi)) + 1/(2 sqrt(phi)) = e^(d0/2). So the
  per-letter rate is the same as Lemma 3. Rewrote README.md and proof.md (Theorem A scope note, Lemma 3 credit, Sec. 7
  and 8, 972 total, second-enumerator description). Added #3917 and its materials to sources.md.
- 2026-12-19T19:15:05Z Full verify run with the rebuilt verify.py: check_output.txt ALL PASS (Claims 1 to 5), 449 s on one core under
  load average about 182 (runs/verify_time.txt, exit 0). Claim 2 now includes the second-enumerator cross-check (14 s
  for Claims 1 and 2). Test src/test_missing_cert.py: an empty certificate makes the tier check FAIL with 16 missing
  entries reported (runs/test_missing_cert.log). One fresh web search, nothing on per-target length lower bounds.
  Updated result.json (title now says the 7 targets besides X, result cites #3917 and the 972 total, notes name #3917
  as closest prior, sources add #3917 and its materials, checker_note 449 s). Correction to earlier entries: the
  phrases "first per-target lower bounds" (18:45:35Z) and "No per-target length lower bound found anywhere"
  (18:30:50Z) were true for the search at that time but are superseded by #3917 for X. Verdict CANDIDATE for the
  seven other targets, the certified enumeration and the five shorter words.
- 2026-12-19T19:40:00Z After the second independent check (verdict candidate, two minor text points): corrected the printed value of d0 in proof.md Lemma 2(d) to 0.7671972 (verify.py uses the formula, no result changes), and cited arXiv:2510.05816 (Sec. 3.1) as the closest general method in proof.md Sec. 8, README.md and sources.md, narrowing the novelty statement. Edits made by the coordinating session, checker rerun afterwards.
