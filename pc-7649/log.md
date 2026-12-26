# Log

- 2026-12-26 08:31 UTC. Prior-work search started. Public issue search: one issue (#8418), a finite-order partial result.
- 2026-12-26 08:35 UTC. Web, arXiv, Zenodo and GitHub searches finished. No public existence result for two exact rational caustics. Closest is arXiv 2107.03499, Theorem 9, which claims the opposite for deformations. Two citation lists could not be loaded because of a rate limit.
- 2026-12-26 08:35 UTC. Report of the prior-work search written. Result: clear.
- 2026-12-26 08:36 UTC. Start. Public issue search: one issue (#8418), partial. Our own proof for 1/3 (PC-8380) read again line by line. No gap found.
- 2026-12-26 08:40 UTC. Second order term and twist recomputed for a general rotation number p/q. Closed formulas found. Exact series code written, ten cases of p/q and n agree. Target raised from the pair 1/2, 1/3 to all pairs 1/2, p/q.
- 2026-12-26 08:41 UTC. Search on the wider claim: nothing found. Second public issue search: no change.
- 2026-12-26 08:43 UTC. Proof written for general p/q, with the sections on the caustics as curves.
- 2026-12-26 08:45 UTC. First version of the checker was too slow (nested iterations). Stopped and replaced by one joint contraction. It now takes about 30 seconds.
- 2026-12-26 08:48 UTC. Checker failed in claim 1 for two reasons. The 3/8 series was cut before its first correction and eps was too large. Repaired with order 7 and smaller eps.
- 2026-12-26 08:49 UTC. Independent double precision fit. Without a cutoff for small singular values it was unstable. With a cutoff the spread falls to roundoff size for 1/4, 1/5, 2/5, 1/6 and 3/8.
- 2026-12-26 08:50 UTC. Finding: for n = 5 and eps = 0.01 the envelope of the triangles is not convex. An unsigned print had hidden this. The checker now reports the sign, and a convex example at eps = 0.002 was added. The theorem is for small eps and is not affected.
- 2026-12-26 08:52 UTC. Deliverables written. Third public issue search: still only #8418. Verdict: candidate.
- 2026-12-26 08:59 UTC. Referee report received. No fatal problem, six points. All are addressed as far as we can.
  Point 1 (Sections 5 to 7 unchecked for general p/q): compared line by line with the 1/3 version, no gap found, new Section 7.1 lists every place where the rotation number enters. The Newton step was run in double precision for six values of p/q. An independent check by an outside expert is still missing, and README.md and result.json now say so.
  Point 2: wording on Lemma 11 of arXiv 2107.03499 softened everywhere to "fails as printed for f = e^{ix}". The sentence on the authors of the announcement was removed.
  Point 3: the wording on "the first tables" is kept with its qualification.
  Point 4: arXiv 2610.24848 opened and added to the nearby results without conflict.
  Point 5: the overlap with our PC-8380 solution is now also a separate note in result.json.
  Point 6: the statement that no explicit eps is certified is now also in the checker note and in the list of open points.
- 2026-12-26 09:01 UTC. Two Newton runs stalled (1/4 at eps = 0.02, 1/6 at eps = 0.005). A finer grid lowers the error level, and smaller eps converges for 1/6.
- 2026-12-26 09:02 UTC. Checker run again: exit code 0. Public issue search: 1 issue(s) name PC-7649 (#8418, no change). Verdict: candidate.
