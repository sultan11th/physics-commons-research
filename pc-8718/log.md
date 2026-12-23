# Log

## 2026-12-23 00:19:54 UTC: first assessment
- Read the problem entry, the earlier accepted issue #4320 and the key passages of the sources.
- Found that arXiv:1108.0537, which claimed the full result, is withdrawn.
- Tested numerically whether the parameter s* excludes distillation below 1/sqrt2. It appears to for v at or above about 0.514. It fails close to v = 1/2. The search is heuristic and proves nothing yet.
- Adding the symmetric point of the hypercontractivity ribbon helps at v = 0.508 but still fails at 0.503 and 0.5001.
- Decision: attempt a proof by the hypercontractivity ribbon.

## 2026-12-23 00:23:14 UTC: prior-work search
- Searched the physics and information theory literature, the works citing arXiv:1409.3665 and the public issues. Found no proof of the full statement or of any named v below 1/sqrt2 for all n with shared randomness.
- Found an all-copies cap in arXiv:0808.3317 (Theorem 2) that must be cited. It is weaker than no gain.
- Confirmed that arXiv:1108.0537 and arXiv:1105.2513 are both withdrawn.
- Found that the s* inequality for v >= 1/sqrt2 already follows from Lemma 5 and Corollary 5 of arXiv:1409.3665.
- Found Phi-ribbon monotonicity (arXiv:2503.03754v1, Theorem 5) as a possible extra tool near v = 1/2.

## 2026-12-23 00:30:33 UTC: key idea, add reverse hypercontractivity
- Grid scan (src/psi_scan.cpp) of the largest correlation allowed per input pair. Forward tests alone fail for v below about 0.52. Reverse tests alone fail near v = 1/2.
- Forward and reverse tests together leave no gain at any scanned v from 0.5 to 0.7. This opens the full question.

## 2026-12-23 00:34:58 UTC: route for the full statement
- Read G. Brassard, B. Salwey, S. Wolf (ITW 2015). It states that an impossibility theorem for the quantum region "is still due".
- Monotonicity of reverse hypercontractivity under wirings follows from a coupling argument, also when the two parties use the boxes in different orders.
- Plan: per input pair, HC tests bound the correlation by a function of the two biases. Then a maximum over a 4-cycle. Three regions: near isotropic (series), near the local edges (lemma), and the middle (grid with witnesses).

## 2026-12-23 00:37:37 UTC: middle region closes numerically
- Grid bound with tangent lines (bilinear on each cell) closes at every tested v in [0.5, 0.7072]. Smallest slack is about 8e-9 at the edge of the lemma region for v = 0.5.
- Next: interval series near the isotropic point, interval check of the edge lemma, then the full certificate.

## 2026-12-23 00:40:51 UTC: two of three regions certified
- Near the isotropic point: 57 blocks of v in [0.5, 0.7072], every interval bound is negative (worst -0.0049).
- Edge lemma: interval check passes on v in [0.5, 0.51]. A control with a larger region fails as it should.
- Next: witnesses for the middle region.

## 2026-12-23 00:42:24 UTC: all regions close
- Middle region certified in floating point on [0.5, 0.7072] (about 980 cells in v, smallest slack 8e-9).
- Found a short entropy proof that forward hypercontractivity is preserved by wirings with different local orders.
- Next: replace the floating point bounds by intervals, add random wiring tests and controls.

## 2026-12-23 00:46:09 UTC: full check program passes
- verify.py uses interval arithmetic for the edge lemma, the near region and the middle region. All five claims pass and all four controls fail as intended.
- Independent check with mpmath at 40 digits (src/independent_check.py) finds the majorant above the exact test values at every sampled point.
- Halfway public issue search: only issue #4320 is listed on this problem.

## 2026-12-23 00:49:28 UTC: final checks
- Added the check that k is positive. verify.py passes on one core in about one minute.
- Public issue search repeated: only issue #4320 (n <= 11) is listed. Fresh web searches found no proof for all n in the quantum range and no use of reverse hypercontractivity for wirings.
- Read the related parts of Forster's thesis (2012). It states the claim as Conjecture 1.
- Verdict: candidate, full solution.

## 2026-12-23 01:02:07 UTC: revision after an independent review
- Arithmetic: the result text, README.md and proof.md now say that the intervals are widened double precision, not directed rounding. Added src/library_accuracy.py, a sampled test of numpy exp, log, sin and cos. Errors are at least 15 times below the assumed bounds.
- While checking this, found that grid probabilities stored as rounded 1-a were treated as exact. They are now enclosed. The smallest slack stays 8.16e-09.
- Entropic forms: now described as known, with arXiv:2211.01788 (Theorem 10.2.2) and arXiv:1702.06260. The new step is named as Lemmas 1 and 3.
- Reverse inequality: the two-function form is cited directly (arXiv:2211.01788, Theorem 8.3.3). The use of a negative exponent in (1.2) of arXiv:1108.1210 is explained.
- README.md now quotes the statements of the open question in arXiv:1409.3665 and arXiv:2310.16386.
- Gap of 1.1e-16 in the line for claim 5: the review attributed it to a box at zero bias. A check of all samples shows another cause. All 675 tight cases have a constant output, where the positivity bound is attained. The smallest gap over all other samples is 2.2e-05. The program now prints both numbers.
- verify.py rerun on one core: all five claims pass, all four controls behave as intended. The 40-digit spot checks were rerun and pass.
- Public issue search repeated: only issue #4320 is listed. Verdict unchanged: candidate, full solution.
