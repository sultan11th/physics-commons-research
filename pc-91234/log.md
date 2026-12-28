# Log (all times UTC)

## Preparation

- 2026-12-27 20:04 UTC. Read the statement. No earlier solution is listed.
- 2026-12-27 20:05 UTC. Multistart search over words with 1 to 5 pairs. Best rate equals B each time.
- 2026-12-27 20:06 to 20:08 UTC. Words with 6 and 8 pairs gave no improvement. Value iteration on the torus of directions gave a weighted rate 3.9e-4 above B on a coarse grid (linear interpolation, not a bound).
- 2026-12-27 20:08 to 20:10 UTC. Dead end: grid potentials for interval deficits carry a bias of 0.01 to 0.03, too large to use.
- 2026-12-27 20:10 UTC. Scan of the singular set of the switching function. The singular control is negative on one branch, and the Legendre-Clebsch condition fails on the other. Not yet written as a proof.
- 2026-12-27 20:10 UTC. Dead end: a deficit scan with free neighbours only split long intervals. Repeated with neighbours of length at least 0.3. Short intervals then cost about 0.3 times their length.
- 2026-12-28 06:22 UTC. Prior-work search finished. No public proof or counterexample found. Closest earlier result: the proposers' bound for off >= 1 and on >= 13/8. One-mode check on a grid: rate 0.243633 at off 4.1, on 1.81.

## Proof, 2026-12-28

Times are read from the clock or from the time stamps of the files. "About" marks the others.

- 06:23 Start. Read the question, the plan and the prior-work search. Public issue search: nothing on the question except the proposal #10950.
- 06:28 Reformulated the upper bound as a subsolution problem on the torus of directions. A plain linear program for a spline cannot be strict on the optimal cycle, where equality must hold. Dead end for a direct certificate.
- 06:33 Exact formulas for the potential along the off arc and the on arc. First attempt with one linear potential per arc. It fails on one side of each switch. Dead end.
- 06:42 Four local pieces with matched correction functions. The linear program for the outer spline then has a solution with a margin. The library solver was too slow, so an interior point solver was written (`src/ipm.py`).
- About 06:55 Design of the certificate: tube around the cycle, spline outside, comparison on the tube boundary.
- 06:53 to 07:01 Interval checker written. First splines nearly pass. The failed rectangles are fed back into the linear program (`src/cut4.py`).
- 07:07 Two splines pass the torus check. One is kept as `certificate.json`.
- 07:10 Second public issue search: nothing new.
- About 07:12 Own audit of the proof. The order of the pieces near the two switching curves had been inferred without proof. The transversality conditions L8 and the overlap zones were added and pass.
- 07:15 Two repairs in the arithmetic: the centre of the interval Newton step is hulled into the derivative interval, and the tail of the logarithm series is bounded as a multiple of the last factor. Neither changed a result.
- 07:16 Full run of `verify.py`: all claims pass in 53 s.
- 07:18 Independent floating point test on two seeds passes. A first version showed an increase of 6e-9, which came from its interpolation tables. With cubic splines in the tables it is about 1e-15. The version without matching functions fails with an increase of 1.77e-4, as intended.
- 07:23 Proof written and compared with the program line by line. Wording repaired at corner points of the tube and at shared boundary points where one of the two potentials lies below the spline.
- 07:25 Final public issue search, search of papers citing the two closest papers, one more web search and a look at the repository of the question: nothing gives the result, and the repository has no later commit.
- 07:27 Final run of all checks from the public folder.
- 07:29 All claims of `verify.py` pass (52 s). Both seeds of the independent test and the interval test pass. The version without matching functions fails with an increase of 1.83e-4 (seed 1). The search was run again from `src/cut4.py` and gave a certified spline after 8 rounds in 152 s (`runs/search_rerun.log`).
- 07:39 Independent review received: no fatal problem, six minor points.
- 07:41 Review points handled. (1) Section 17 of the proposers' `proof.md` is now cited: it names a bounded function on the pair of directions as one option to certify a positive answer. (2) The arc tangent routine of `verify.py` now tests that the library value is less than $\pi/2$ away from the true value, and Section 10 of `proof.md` derives why the test is enough. (3) README and Section 8 of `proof.md` say that the function is not continuous and why its jumps are harmless. (4) `result.json` names the proposal in `builds_on`. (5) Public status of the proposal and its repository checked again: no new commit and no issue on the question. (6) Thin margins: no change needed, neither $B$ nor the certificate was rounded.
- 07:41 All checks run again after the change. `verify.py` passes all claims in 52 s with the same counts and margins as before. The independent test (two seeds) and the interval test, now with arc tangent arguments up to 1e300, pass. The version without matching functions fails, as intended. With a deliberately shifted library arc tangent, shifts of 1.7 and more are rejected, and a shift of 1.0 still gives a correct enclosure.
