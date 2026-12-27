# Log

Note on times. The entries marked 07:41 were written together at the end of the first reading. The files of those computations date from 07:38 to 07:40. The entries from 09:39 to 09:46 were first written together at 09:48. Their times were corrected later from the times of the files they describe, so they are approximate (to a few minutes).

- 2026-12-27 07:41 UTC. Read the problem and its sources. No proof for general acute angles was found in four web searches.
- 2026-12-27 07:41 UTC. Derived an explicit wedge solution and reflection phase for every acute angle.
- 2026-12-27 07:41 UTC. Checked the proposed coefficient against the phase formula at nine angles. All eight printed decimals agree.
- 2026-12-27 07:41 UTC. Checked wedge fields. Two early failures came from poles close to the integration path and improved after the path or the circle radius was changed. A residual of 5e-6 at angle 0.22 is not explained yet.
- 2026-12-27 07:41 UTC. Compared triangle spectra and true counts with the predicted levels. They agree, with slower convergence for an edge wave near threshold.
- 2026-12-27 07:41 UTC. Dead end. Comparison with angles pi/(2q) alone gives only an O(T) error.
- 2026-12-27 08:04 UTC. Prior-work search finished. No public proof of the law for general acute angles was found. The edge coefficient is close to a published wedge trace (arXiv 2611.02733), with numerical agreement at five angles. Some classical papers on oblique beach waves could not be opened.
- 2026-12-27 09:36 UTC. Public issue search: no issue names this problem. Worked out the full proof chain for every pair of angles in (0, pi/2], with a completeness argument that needs no rate in the planar index theorem.
- 2026-12-27 09:39 UTC. Wrote the checking program. A first version was too slow and was stopped. After a coarser quadrature with more nodes per cell it runs in about 30 seconds. All five claims pass. The residual at small angles seen earlier is gone (now about 1e-12), so it came from the quadrature.
- 2026-12-27 09:42 UTC. Replaced a negative control of claim 2 that only printed a message by one that is computed.
- 2026-12-27 09:43 UTC. Random test of 60 triangular tanks at three values of T. Planar level numbers agree in 180 of 180 cases, full counts in 179. The exception (angles 0.3107 and 1.4745, T = 16.01) is off by 1 and has an edge wave close to its threshold.
- 2026-12-27 09:46 UTC. Wrote the proof. Checked by hand the special angles, threshold angles, zero wavenumber, equal edge levels at both corners, and right angles.
- 2026-12-27 09:48 UTC. Repeated the public issue search, a web search for the exact claim and for the general theorem, and a check of the proposers' repository (no new commit). The citation service failed for arXiv 2007.15160, so a web search was used. Nothing public gives the law at general angles.
- 2026-12-27 10:08 UTC. A review found no gap in the proof and listed seven minor points. All are handled in the entries below.
- 2026-12-27 10:08 UTC. Tightened the checking program. Level numbers and counts must now agree exactly, level errors must be below 0.03, 0.01 and 0.005 in the three tests and must fall as T grows, the ratio to T^(2/3) must stay below 0.25 (0.3 for the rectangle), and the mean remainder divided by T must be below 5e-4 at the largest T. All checks still pass. The tolerances were chosen after the errors had been seen.
- 2026-12-27 10:08 UTC. Added three tests: number of planar levels at 90 random T (no mismatch), the explicit bounds of Lemma 1, and the explicit bound of Lemma 11 in 400 random cases.
- 2026-12-27 10:08 UTC. Rewrote Lemma 1(c) and Lemma 11 with explicit constants. Read the contour argument and the completeness argument again. No error found. An outside expert has not read them.
- 2026-12-27 10:08 UTC. README, sources and result file: credit for the function C, for the suggestion to use Peters' ideas, the survey arXiv 2604.11526, and the missing uniformity near special angles.
- 2026-12-27 10:08 UTC. Final run of the checking program: all five claims pass in 32 seconds. The random tank test was run again and gave an identical file. Public issue search and the proposers' repository: nothing new. The verdict stays the same.
