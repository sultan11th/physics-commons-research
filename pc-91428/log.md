# Log

- 2026-12-29 20:19 UTC: Read the problem and the proposers' note. Searched single excursions, closed paths and extremals numerically (floating point). No path below M was found. One candidate lemma failed (a second switch can follow an interior first switch). Two web searches found no earlier theorem.

- 2026-12-29 20:27 UTC: Prior-work search over papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages. No proof or counterexample found for 4/5 < c < 1. The closest source is the proposers' note (c <= 4/5). One citing list and one thesis PDF could not be read.

- 2026-12-29 20:31 UTC: Split each excursion at its largest heading and found an exact identity for the cost of a half path. A single quadratic Lyapunov function works for largest headings up to about 1.9 at c = 1, but not up to pi.

- 2026-12-29 20:37 UTC: Second branch added. A constant offset in it failed. An offset that depends on y + cos(theta), which never decreases along a path, works numerically for all c in [0.8, 1].

- 2026-12-29 20:44 UTC: Eliminated the position by the S-lemma. Found short multiplier lists by floating-point search. One of the four lists for family (R) was too poor at first and was replaced.

- 2026-12-29 20:46 UTC: Interval covers for all seven cases completed. Wrote verify.py. All claims pass, the negative controls are rejected.

- 2026-12-29 20:48 UTC: Adversarial local search (1440 starts) found no violation beyond rounding error. Public issue search: no issue names the problem. The proposers' repository still has one commit. Three more web searches found no theorem on this problem.

- 2026-12-29 20:52 UTC: Uniqueness proved from the strict inequalities. Wrote proof.md, README.md and result.json.

- 2026-12-29 21:03 UTC: Revision after an independent report (no fatal problem, six minor ones). The wording of claim 3 was too wide: it left out the restriction theta1 - theta >= pi/2, without which the sentence is false. The proof and the interval cover always had it. Claim 4 now states its restriction on theta. The checker refuses negative arguments of its cosine and sine enclosures, and tests this. The range c <= 4/5 is marked as cited from an unrefereed note. Fact 1 has one more digit. The status of the uniqueness proof is stated. verify.py was rerun and all claims pass. Three earlier times in this log were estimates and were corrected from file times.
