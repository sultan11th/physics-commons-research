# Log

- 2026-12-28 07:25 UTC. Read the problem and the discussion. No earlier answer found.
- 2026-12-28 07:30 UTC. Opened the sources. Two web searches found no comparison of axial and general designs.
- 2026-12-28 07:31 UTC. Built a relaxed solver for the two angular sectors. Gradient and half-space checks passed. General designs beat axial ones by a factor of 10 to 22.
- 2026-12-28 07:32 UTC. High contrast, finer grid and conductor-like starts. The gap stays. Conducting plates with holes and rings all attract.
- 2026-12-28 07:33 UTC. Cutting a conducting plate at radius L raises the force by about c/L once azimuthal conduction is removed. First finite-contrast runs were invalid because of a variable name clash. They were repeated.
- 2026-12-28 07:34 UTC. Finite-contrast tensors. Small gap at contrast 3, factor 3 at contrast 10, large gap at contrast 100. Axial runs at contrast 100 and 1000 converged poorly.
- 2026-12-28 07:36 UTC. Longer restarts at high contrast. Best axial value 4.6e-6, best general value 1.54e-4. These are local optima, not bounds.
- 2026-12-28 07:37 UTC. Decision to attempt a proof of a strict gap at large contrast.

## 2026-12-31 10:23 UTC: prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and personal pages. No source compares the axial and unrestricted suprema at fixed contrast. The closest is issue #12539, which bounds the difference by O(chi^8) at small contrast. The main target stays open.

## 2026-12-31, proof session
- 10:23 UTC. Public issue search. Only #12539 names this problem.
- 11:39 UTC. First complete argument, for designs in a bounded container away from the axis. Obstacle: current escaping along conductors to the axis or to infinity.
- 11:45 UTC. Changed the comparison from the limit of infinite contrast to one unit of contrast. The gains must then be summable.
- 11:54 UTC. Logarithmic energy estimate and hyperbolic decay estimate remove the container. Exact gain formula found. The question is settled on paper with the answer No.
- 11:56 UTC. All inequalities tested on random axial masks. A first version showed violations for masks touching the plane. The cause was a discretization error at the plane, which was corrected.
- 11:59 UTC. Proof written.
- 12:01 UTC. Checker run. The two-dimensional layer test failed on a coarse grid (error floor of the radial grid). A finer grid shows errors that halve with each doubling of the number of layers. The test now uses that grid and a stricter condition.
- 12:02 UTC. All claims pass. Repeated the prior-work search (issues, citing papers of arXiv:1911.10295 and arXiv:2412.01483, four web searches). Nothing gives this result.
- 2026-12-31 12:03 UTC. Deliverables written.

## 2026-12-31, revision after an independent review
- 12:13 UTC. Independent review read. It found no gap in the proof and listed seven points on presentation and on the checker.
- 2026-12-31 12:14 UTC. All points handled. The absence of a named contrast is now stated in the first lines of the README and in the theorem section. In the checker the unexplained factor sqrt(2) in the test of (4.1) was removed, so the test is now stricter, and the discrete sum is explained. The line for claim 1 now says that the theorem itself is not tested by the program. In the proof, symbols with two meanings were renamed (coefficient, projection, sets, integers, correctors, trial functions, small numbers). The form of the minimizer in Lemma 5 is now justified. The problem is cited by its number, and the expectation stated in arXiv:1911.10295 is quoted. No mathematical statement changed.
- 2026-12-31 12:14 UTC. Public issue search repeated, nothing new. Checker rerun, all claims pass.
