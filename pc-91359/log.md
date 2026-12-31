# Log
- 2026-12-29 22:36 UTC. Started. Read the problem entry, the proposal and the source passages.
- 2026-12-29 22:43 UTC. Linear programs over CHSH-saturating strategies done (up to five quadruples per party). No counterexample. Found the walk description of these strategies. First isotropic run was wrong (one sign class missing) and was fixed.
- 2026-12-29 22:44 UTC. Wrote the plan.

## 2026-12-31 09:16 UTC Prior-work search
Searched papers, citing papers, public issues, theses, GitHub, Zenodo and the web. No public proof of the full disk for all lists was found. Partial results are public: an arc near c=s, the disc of radius 0.99931, and all cases with one list of at most four entries. Three theses (Hirsch, Bowles, Toner) could not be read.

## 2026-12-31 09:16 to 10:10 UTC One-party approach and limit models
Tried laws for one party with the best response of the other. Explicit three-jump laws work in several limits, but an exact response could not be proved. Dead end for a proof.

## 2026-12-31 10:10 to 10:40 UTC Two-party reformulation
Found one angle for both parties for which CHSH is saturated everywhere. Local models become mixtures of walks on an 8-cycle, and the condition becomes linear in the signed jump-pair measure. Built an exact finite scheme for continuous angles and solved it by linear programming at single ratios s/c.
Linear programs on finite lists with exact pricing over all strategies showed no violation for s down to 0.0001 with at most 16 settings per side. This is evidence only.

## 2026-12-31 10:40 to 11:21 UTC Certificates for intervals of s/c
Wrote the interval checker with second-order jets in s/c. First version lost margin because it bounded the correction walk by walk. The joint Taylor enclosure of the capacity balance removed that loss. Two cross-checks first failed because of errors in the tests (a sign for jumps shifted by 180 degrees, and an index of the far marginals). After correction both agree. Certified s/c in [0.2,1].

## 2026-12-31 11:21 to 11:33 UTC Attempt for s/c -> 0
Tried a grid of fixed size with one long cell per strip. The linear programs with 10 to 14 cells were not feasible (capacity use 11 to 75 instead of at most 1, growing as s/c decreases). Dead end in this form. The range of small s/c stays open.

## 2026-12-31 11:33 to 12:03 UTC Extension of the range and review of the proof
Reread the written proof line by line. Found one edge case: the double 0.2 is larger than 1/5 by about 1e-17, so the end point 1/5 itself was not covered. The end point of the theorem is now an exact fraction that lies inside the first window, and CLAIM 3 tests this.
Windows with 14 cells extended the certified range from 0.2 to 0.172785. The window from 0.17 failed (capacity use 1.01 in the linear program). A grid with 16 cells failed because the starting basis was degenerate. Stated range: s/c in [0.173,1].
Final run of the checker: 47 windows, all five claims pass, exit code 0, 327 s.

## 2026-12-31 12:21 to 12:29 UTC Revision after an independent review
The review found no error in the theorem. All points it listed were changed.
1. The proof did not say that a step of X or Y is a jump of f or g only in every second quarter turn, and that the density is taken in the cell where the jump sits. Sections 3 and 5 now define the shifts and say this. The program already worked this way, so no certificate changed.
2. The overlap of method with public issue #14638 is now named in the README and in the result file.
3. The open part is stated for lists with at least five entries on both sides, because one list with at most four entries is covered by earlier results.
4. The checker now asserts that the matrices built from the dyadic weights are exact, rounds the residual bound of Lemma 5 outward, and prints the margin of (C5) and the Neumann constant.
5. The README keeps the statement that the region is incomparable with the disc of issue #14888 and that the whole question stays open.
Rerun of the checker: 47 windows, 109 sub-windows, all five claims pass, exit code 0, 322 s.
