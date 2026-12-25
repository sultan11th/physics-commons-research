# Log

Times are from `date -u`. Where several steps were written down together at the end of a stage, they share one entry, because the single steps were not timed.

- 2026-12-24 22:46 UTC, end of the planning stage. Steps of this stage:
  - Read the problem entry. No earlier issue or accepted result on this problem.
  - Opened the survey, two papers on slow escape and one on logarithmic tracts. The survey states the question as open. The thesis page was blocked by a bot check and was not read.
  - Three web searches found no newer result for general direct tracts.
  - Dead end: full covering of an annulus is false, since w0 + exp z omits w0 in its tract.
  - Numerical check of coverings for eight entire functions. At most one of 1154 target values was missed in each case. A first version of the script was too slow and was stopped.
    The numbers come from the faster version.
  - Sketched a proof through Ahlfors covering surfaces with at most one missed disc. Not yet a proof.
- 2026-12-25 07:25 UTC, end of the prior-work search. Steps of this stage:
  - Web, Zenodo, GitHub and public issue search. No answer to Question 5.15 found. Closest is Waterman, Theorem 1.3.
  - Not read at this point: the thesis (two hosts refused), Xuan and Zheng (abstract only), and arXiv 1607.00461 (broken download).
  - Other questions of the same survey were answered in public in December 2026, so the search had to be repeated before release.
- 2026-12-25 07:32 UTC. Found the proof. The covering surface route was replaced by a simpler area-length inequality in the half plane, which gives a Schottky theorem for tracts
  with a bound linear in the larger omitted value. This removes the problem with targets at different scales.
- 2026-12-25, between 07:32 and 07:35 UTC. The publisher's PDF of Xuan and Zheng could now be fetched, and all nine pages were read with a PDF reader. This replaces the 07:25 status.
  Their slow escape theorem (Theorem 5.1) is about one explicit family.
- 2026-12-25 07:35 UTC. Started a first version of the checker. It was too slow and was stopped after about ten minutes. A negative control in check 3 was badly chosen (rounding) and was replaced.
- 2026-12-25 07:49 UTC. Full proof written. All five checks pass. Public issue, web, Zenodo and GitHub searches repeated, no competing result.
- 2026-12-25 07:50 UTC. Proof reread against the constants and edge cases.
- 2026-12-25 08:06 UTC. Started the revision after a referee report, which found no fatal problem and seven minor points. Public issue search repeated, 0 issues.
  - (F2): the text now says that the source assumes piecewise smooth boundaries and that the reduction to an analytic boundary is what makes it applicable.
  - Checker: the claim lines now say "illustration". Added a function with two tracts and a critical point in the chosen tract, with a control orbit that leaves the tract. Its first run failed,
    because the branch of the logarithm was chosen by rounding down. With the nearest branch it passes (largest deviation 3.06, allowed 8).
  - Lemma 1: the lower bound for the plane minus {0, 1} is now credited to Hempel and Jenkins, with the sharp constant, after opening a paper that states it. It is not claimed as new.
    The density formula in the checker was made stable near 0, and the samples now reach moduli from 1e-60 to 1e60.
  - Lemma 5: U is connected, now stated with its reason. Nodes: the condition Phi(t) > log R is stated. The use of the analytic boundary is stated.
  - Sources: duplicate entry merged, the way Xuan and Zheng was read is stated. The thesis was tried again and refused (HTTP 403).
- 2026-12-25 08:09 UTC. Full checker run: all five checks pass, exit code 0. Revised deliverables final, verdict unchanged.
