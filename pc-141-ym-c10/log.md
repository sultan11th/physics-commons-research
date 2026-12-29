# Log (UTC, 2026-12-29)

Times are `date -u` stamps. Times marked (file) were not noted during the work. They are read from the time stamps of the files that the step wrote.

* 01:14. Start. Read the problem, the plan and the prior-work notes. Public issue search: no new post on YM-C10 since #9048.
* 01:17 (file). Opened #7938 (full proof), three Zenodo papers by Yates, arXiv:2510.22788. The free energy rate of Yates has constants that depend on the group.
* 01:24. Opened arXiv:1602.01222 Section 2 and the abstract of Boiko. New route for the joint moments. The first plan smoothed one factor only and gave beta^{-6/23}. Smoothing all factors together makes the errors summable and gives beta^{-1/2}. Parity then gives beta^{-3/5} for even words.
* 01:26 (file). Monte Carlo on 4^4, ten runs of 75 s (`runs/mc4_*.log`). The cubic cell moment agrees with the predicted (1-N^{-2}) c0.
* 01:27 (file). Exact formula c0 = 60 t^2 - 6 t + 3/4.
* 01:28 (file). Opened #6570 and #7196.
* 01:36 (file). First version of the proof and of the checker written, first complete checker run finished. Two ingredient tests failed and exposed two slips in the written proof: the order of two factors in the SU(N) version of (6.2), and the place of the insertion in (4.9) when the varied link closes the loop at its base point. Both were corrected in the proof and in the test. No estimate changed.
* 01:37. Sections of the checker rerun after the corrections. One order-of-convergence test was moved to smaller step sizes with the same threshold. Second prior-work search (public issues, citing papers, web, thesis search, Zenodo). The Zenodo keyword query returned unrelated records and is not evidence. No rank-uniform weak-coupling result found.
* 01:38 (file). Read the new neighbouring post #12480. It is compared in the README.
* 01:40. Tests of the printed numbers tightened to the printed digits.
* 01:41. Public issues read again: nothing newer than #12480. Two runs of the checker had overlapped and mixed their output file. That file was discarded.
* 01:44. One clean run of the checker, all claims pass.
* 01:58. A report on the submission arrived. It found no fatal problem and listed eight points. Public issues read again: nothing newer than #12480, nothing new on YM-C10.
* 02:00. Changes made after the report. Checker: exact tests of the strip formula, the cube identity and the SU(N) colour sums, one more negative control (two factors in the wrong order), and the integral for t taken to s = 2000 with a bound for the rest. Texts: the fixed-N consequence of Chatterjee's theorem and convexity is stated and proved as a remark, the open statement of #9048 is quoted, the place in the chain #6570, #7196, #7938 is stated, and it is said that factorization at fixed beta is not proved. The times in this log were made exact. The claim stays "partial result" and nothing is claimed at beta = 10.
* 02:02. Complete run of the changed checker: 2 min 4 s, exit code 0, all six claims pass, eight negative controls rejected. Public issues read again: nothing newer than #12480.
