# Log (UTC)

- 2026-12-25 22:21 Start. Read the problem entry. No earlier public issue on the problem.
- 2026-12-25 22:21 to 22:26 Read the two arXiv papers and the main parts of the Hexagon preprint. Formed a conjecture: the threshold lies at height H(n) + 2.
- 2026-12-25 22:26 to 22:28 Landing law tested on a true parameter, plateau merging tested in the model. Both as predicted.
- 2026-12-25 22:28 Dead end: the decoder test in double precision gave false failures from cancellation.
- 2026-12-25 22:29 Decoder repeated in high precision: 1 failure in 27,000 trials.
- 2026-12-25 22:30 Two-step decoding: failure tail decays with the allowed error, errors do not compound. Two steps only, leading-order model.
- 2026-12-26 10:18 Prior-work search finished. No public source found for irregular sequences. Closest: Hexagon preprint, Theorems B and C, regular sequences only. It already gives ergodic examples below height H(n) + 1.
- 2026-12-26 13:21 Work session started. Public issue search: no issue on this problem.
- 2026-12-26 13:35 Sharper statement than planned: a criterion through the counting function of log G and a family of functions M_j. The critical depth is log_2 of the height. Both directions sketched completely.
- 2026-12-26 13:35 The planned decoder uses all points Re s_j. That fails after a big jump followed by many close moduli. Replaced by the lacunary set of doubling jumps, which needs no growth bound.
- 2026-12-26 13:52 A comparison of two failing runs gives an exact criterion for every G. The proof was rebuilt around it. The earlier version needed the sum of 2^-d to converge and left a gap.
- 2026-12-26 14:00 Proof reread line by line. One constant in Lemma 8 corrected (case split at e^{v+2}).
- 2026-12-26 14:10 First runs of the checker. Failures were in the test code: too much precision (10 minutes), a wrong derivative product in the landing test, a float tolerance that rounded to 1, two controls that were badly chosen (thresholds and inputs changed). No statement of the proof was changed because of them.
- 2026-12-26 14:13 Checker passes all six claims in 69 seconds. Prior-work search repeated, nothing found on irregular sequences. No public issue on this problem.
- 2026-12-26 14:18 Separate test by iteration of true maps: levels merge after a plateau (KS 0.039, noise 0.073), not without one (KS 0.590).
- 2026-12-26 14:20 Deliverables final. Public issue search: still no issue on this problem. Verdict: candidate, full solution.
- 2026-12-26 14:34 Revision after the report (no fatal problem, five minor points). Checker lines now say "supporting checks for claim n". Added: no explicit threshold and the late onset in claim 5, where a critical reader should start (Lemma 12 and the label gaps in Lemma 13, not testable numerically), that nothing depends on the AI-generated preprint, and the full wording of Question 5.12 checked in the paper. Lemma 8 was read again line by line. In case (b) the radius is now stated as at most 1/8, which is all that is used. The true-map program was run again with identical output. Checker rerun, all six claims pass. No public issue on this problem, no new version of the closest preprint. Verdict unchanged.
