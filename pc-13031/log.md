# Log
- 2026-12-31 14:57 UTC. Read the problem entry. The public issue index lists no earlier issue on this problem.
- 2026-12-31 15:01 UTC. Tested on a perturbed squaring map of P^2 that homoclinic coordinates can be read from cycle multipliers. Agreement to 12 digits for two random maps.
- 2026-12-31 15:04 UTC. Checked the first-order formula for cycle multipliers near the power map and the linear independence of the multiplier functions for periods 2, 3 and 4. The period 5 run reached its time limit and gave no result.
- 2026-12-31 15:05 UTC. Wrote the plan. Two steps of the proof are still open.

## 2027-01-01 23:48 UTC
Prior-work search (papers, citing papers, public issues, theses, GitHub, Zenodo). The case 2 <= d <= N is already public (issue #16411). No source found for d > N. arXiv:2609.09858 Theorem D is a usable tool for the globalization step.

## 2027-01-01 23:50 UTC to 2027-01-02 01:43 UTC
- Read issue #16411 and its proof. The open range is d > N.
- Dead ends: recovery from homoclinic data, a valuation and properness argument on the closure of the radial directions, and a second order argument with a product map for N = 2 (the matrix is singular there).
- Computed the ranks of the fixed point data numerically for N = 2, 3, 4. Found that the data up to scale leave at least two radial directions in common.
- Proved local injectivity by a second order expansion at a map with coordinates x_i A_i(x^(d-1)). The Lefschetz property gives N >= 3. For N = 2 a special matrix and weights are needed.
- Found the surface of pairs {p,q} with F(p), F(q) on the line pq. It is the same for all radial deformations. This gives the end of the proof for (N,d) ≠ (2,3).
- The case (2,3) needs another argument, since the canonical class is not ample. Used the residue theorem and the Baum–Bott formula.
- Wrote verify.py. All checks pass in 3 s.
- Independent search for other maps with equal fixed-point spectra, N = 2, d = 3 and 4, six seeds each: 49 solutions, all conjugate to the start map.
- Repeated the prior-work search (papers, citing papers, theses, GitHub pages, Zenodo). Nothing found for d > N.
- 2027-01-02 01:43 UTC. Public issue search: only #16411 is listed. Wrote proof.md, README.md and result.json.

## 2027-01-02 02:00 UTC to 02:06 UTC (revision after an internal check)
- README title and first sentence, Theorem B and result.json now say that d <= N is issue #16411 (cited) and d > N is new.
- Credit added: the family x_i A_i(x^r), its normalization and the separation by characters are also in #16411.
- Added the comparison with twin vector fields (Ramirez, Llibre and Valls). Dead end: the repository copy of the second paper could not be reached, so only its bibliographic record is cited as opened.
- The remark on N >= 3, 4 <= d <= N is now Proposition 11.1. It goes through the sections one by one.
- New exact tests in verify.py: Proposition 2.1 class by class for twelve pairs (N,r), the steps (c) and (d) at the special matrices (672 cases), the bilinear form of Section 3.4 (II) for 5 <= r <= 30, ranks for d = 6 and 7, and three more negative controls. All pass. The general cases still rest on the written proof, and the README says so.
- Section 3.4 (II): the step to small e is written out.
- Stated that the case (2,2) and its meaning for quadratic plane maps belong to #16411.
- The program no longer prints its running time, so check_output.txt equals its output.
- Public issue search repeated: only #16411 is listed.
