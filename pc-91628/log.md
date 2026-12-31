# Log (UTC, 2026-12-31)

- 09:28 Start. Public issue search: no other submission on this problem.
- 09:34 Half-line resolvent, reflection law and Wiener-Hopf formula derived. Tested in `src/explore.py`. The solvable walls A=2v/(l+v) are reproduced to 10 digits. The probe cut a slowly converging sum in A(k), so its value of ell was wrong in the sixth decimal. Replaced by a power series.
- 09:36 First certificate. The lower bound was good. The upper bound was poor (error 2e-5 with 3000 cells), because both shares of a cell were rounded up separately. Repaired by keeping the cell mass fixed and moving the uncertainty to the left point.
- 09:38 Certificate with 6000 cells: 2.32481022 < ell < 2.32481023 (`src/cert.py`, `runs/cert_6000.log`).
- 09:41 Exact chains to 1/p=64, N=2560 (`src/chain.py`, `runs/chain_small.log`, `runs/chain_big.log`). Observed: the finite-size correction is of order 1/(Np), so chains are compared through h=(j+a)/(N+2a).
- 09:43 First full run of the checker: claim 1 failed because the inversion of this profile was coded wrongly (2fp/N in place of 2f/(Np)). Corrected.
- 09:46 Second run: all claims pass. Proof read line by line. Lemmas 2.3, 2.4, 3.2 and 6.2 reworded, existence for the fully absorbing wall added.
- 09:48 Last searches (issues, citing papers, web, theses, personal pages, general theorem). The value 1+2/pi and the function H turned out to be known from the two-dimensional Milne problem. Credited in all files. No source with the result itself.
- 09:50 Final run of the checker, output in `check_output.txt`.
- 10:03 Report read. No fatal problem. Four small points corrected. The error bound in part (b) is now stated for $\ell$ itself, with the factor 1/2 included (`proof.md`, `README.md`, `result.json`). A wrong comment and function name in `verify.py` were replaced (the code averages over the semicircle law, it does not use Bessel functions). The chain sizes N=480, 640, 1120 were added to the finite-size paragraph. arXiv:1410.8701 was opened and cited. The fifth point (the problem is a pending proposal) needs no change here.
- 10:04 Checker run again: exit 0, all claims pass, same digits. Public issue search: no other submission.
