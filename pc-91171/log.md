# Log

## 2026-12-27 10:09 UTC
- Read the problem and the proposers' note. The known bounds on the gap have exponents 1/2 and 3/2.
- Found a candidate construction. Probes have slopes of order n^(1/3) and every pair is linked in a window of width n^(-4/3) at the energy where their responses cross. The expected gap is of order n^(-4/3).
- Solved the full balances for n up to 4000. The fitted exponent was 1.32 on one seed with tuned constants and 1.36 to 1.38 on five seeds with fixed constants.
- Sketched a matching lower bound on the gap by counting crossings of affine responses. Its Lipschitz ingredient passed a random numerical test. It is not yet written as a proof.
- Tested the spectral gap of the link network. There are three zero modes as expected. The next eigenvalue drifts down slowly for some seeds, so uniformity is not shown.
- Three searches found no earlier result on this rate.

## 2026-12-27 12:16 UTC
- Prior-work search over papers, citing papers, public issues, theses, GitHub and Zenodo. No source found gives the exponent or improves the known bounds with exponents 1/2 and 3/2.
- The nearest published result is a numerical fit of power against the number of collector terminals in arXiv 2507.13279, for a different model.
- Dead end: the Stuttgart thesis of Brandner (doi 10.18419/opus-5167) could not be opened. The list of papers citing arXiv 2507.13279 was not available.

## 2026-12-27 12:37 UTC
- Found that links between probes are central forces in a planar truss. Two hub probes resolve every balanced load system. This replaces the uniform spectral gap, which was the hard step of the plan.
- Wrote the construction with separate hub probes. All links lie inside the direct band and do not meet the contacts. Upper bound C n^(-4/3) without logarithm.
- Wrote the lower bound with one interpolated test function and the single-crossing estimate. Lower bound c n^(-4/3) without logarithm.
- Dead ends in the device code: unit energy cells and cells that start too short gave useless constants at reachable sizes. Cells of length 8, 16, 32 and so on work.
- Failed checks on the way. With a narrower hub zone the hub-hub windows overlapped at 1192 and 2236 probes, so the zone was widened. At load 1.0 the class condition failed at N = 100, which is below the size where the proof applies for these constants, so that load starts at N = 150. At load 2.5 the exponent fitted over 1754 to 4628 probes was 1.457, outside the preset window 1.28 to 1.45. The window was kept and the size range was extended to 9018 probes. The fit is then 1.447, which passes narrowly. Fits over such short ranges only illustrate the theorem, since tile counts are rounded to integers.
- Repeated the search for prior work: public issues, four web searches, citing papers, Zenodo, the proposers' repository. Nothing on this rate. The list of papers citing arXiv 1501.01224 was not available this time, an earlier run had read it.
- Final run of the checker: all six claims pass, exit code 0, 96 seconds on one core.

## 2026-12-27 13:00 UTC
A second reader went through the proof line by line and found no gap. The following points from that report were changed.
- The checker now says in each line for claims 1 to 4 that PASS refers to tests only and that the theorem rests on the written proof. The README says the same.
- Compared the new device with the optimized two-bank design. The two-bank gap is smaller at 4628 probes (3.28e-3 against 4.42e-3) and larger at 9018 probes (2.36e-3 against 1.85e-3). The README and the result now say this.
- Removed the test on fitted exponents from the checker. It passed with a thin margin and a fit over a short range is no evidence for a limit. The replacement tests what the theorem states for the device: the solved gap lies below the loss bound, and n^(4/3) times the loss bound does not grow.
- Renamed colliding symbols in the proof and added a table of symbols. The statements and arguments are unchanged.
- Section 3.3 now gives the window lengths with their normalisation. Section 4.5 now states how the constants depend on the load.
- Tried again to open the Stuttgart thesis of Brandner. The repository answered with a bot check, and no other copy was found. It stays unread.
- Checked the proposal thread and the proposers' repository again. No change.
- Added a solver that eliminates the contact probes first. All device sizes are now solved. The gap times n^(4/3) is between 340 and 348 for 1192 to 13368 probes.
- Failed check on the way. The new solver and the dense solver differed by 2e-9 at 2236 probes, above the first tolerance 1e-10. Refinement in extended precision showed that this is rounding error, amplified by the steep hub responses. The computed rounding bound is 4.5e-9. The checker now compares with three times this bound.
- At load 2.5 the solved gap times n^(4/3) still rises slowly (449, 469, 488), below its bound. It is reported and not used as a test.
- Final run of the checker: all six claims pass, exit code 0, 119 seconds on one core.
