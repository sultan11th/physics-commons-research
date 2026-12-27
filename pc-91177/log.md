# Log

- 2026-12-27 12:34 UTC. Read the problem entry, the proposal thread and its proof. No earlier answer in the public issue search.
- 2026-12-27 12:37 UTC. Scanned the minimum escape probability over spin, orbit and latitude at 43 radii. No violation found.
- 2026-12-27 12:38 UTC. Tested closed-form bounds on the two escape cuts. The outer one is nearly exact. The horizon test for the inner one fails for r-1 above about 1.6.
- 2026-12-27 12:39 UTC. Checked four sources with an independent root-based ray classification. All agree within 1.1 standard errors. A first box-count estimate was invalid because coarse boxes were wrongly discarded. It was redone with finer boxes.
- 2026-12-27 12:40 UTC. Tested the near-horizon derivative with fine quadrature. It is positive near the minimising corner.
- 2026-12-27 12:41 UTC. Tested high latitude and low spin. The smallest gap found is 0.22.
- These are floating-point tests. Nothing is proved yet.

## 2026-12-27 12:52 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No source gives the global lower bound for inclined stable spherical orbits. The proposal gives the sharp near-horizon limit and the bound for r>=24. An announced paper on off-equatorial escape probability (arXiv 2011.04380) was not found.

## 2026-12-27 12:53 to 13:21 UTC Proof (times from file timestamps, to the minute)
- 12:57 UTC. Split the escape probability around the plane u=v. The main term is a closed form, the remaining gain and loss are one-dimensional integrals of size sqrt(r-1).
- 13:01 UTC. A second set of box coordinates with the azimuthal velocity as a variable needed far more boxes. Dropped.
- 13:04 UTC. Found a second bound from the radial marginal and the conditional azimuth law. It works from r-1 about 2 upwards.
- 13:05 UTC. One four-parameter box suffices for r<=24. The first bound is divided by sqrt(r-1), so the cover reaches the horizon end.
- 13:14 UTC. The cover with margin 0.04 min(sqrt(r-1),1) is complete with 864,473 leaves. The checker passes in about 45 seconds.
- 13:14 UTC. A high-resolution test flagged 2 of 2,160,000 rays. Both were tangential rays whose quartic root coincides with the emission radius up to rounding. Such rays are now reported as unresolved.
- 13:15 UTC. Random tests of the certificate: no source in 4,800,000 points of boxes labelled empty, and all leaf bounds stayed below the bounds at sampled sources.
- 13:15 UTC. Repeated the public issue search, the citing-paper lists of arXiv 1910.12682 and 2010.07330, and web searches for papers, theses, personal pages and records. No earlier or competing answer found. The proposal repository still has one commit.
- 13:20 UTC. Ran the search again from the files in src/. The certificate came out byte for byte the same.
- 13:21 UTC. Last public issue search: no issue names this problem.

## 2026-12-27 13:39 to 14:04 UTC Revision after the report
- The report found no fatal problem and listed five points. All were treated.
- Added to section 2 of the proof why the lower bound of v may be used on boxes that contain b=0. No source with b=0 satisfies its hypothesis.
- Added a remark after Lemma 4 on the case of a negative second argument. Such a box contains no source.
- Merged the duplicate entries in the source list. Each source is now listed once.
- Wrote a second implementation of the leaf test with mpmath.iv. In a first sample, 17 leaves of the two bounds came out slightly below the goal. The cause was its choice of the free test radii. With equal radii the two programs agreed to about six decimals on all 17. Four empty boxes were not recognised, because the second program did not use the sign of the numerator of v when b can be 0. Both points were fixed in the second program.
- 13:59 UTC. The second implementation finished on all 864,473 leaves. None failed. 4 leaves had to be halved.
- The comparison showed that the checker discarded boxes with v below its lower limit only through a later test. The discard was valid. It is now written as an explicit condition.
- 14:00 UTC. With this change the search gives a tree with 864,453 leaves, not the same file as before. The shipped certificate is unchanged and passes both programs.
- Repeated the public issue search and looked at the proposal thread and repository. No new solution, and the repository still has one commit.
