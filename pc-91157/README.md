# PC-91157: the minimax rate for the GLE memory kernel is (log log N)^(-1/2), so the answer is No

**Question.** Is there a constant C with R_N <= C / log N for all N >= 3, where R_N is the minimax L2 risk for a completely monotone memory kernel (class K_CM^(2)) from N noiseless velocity samples at unit step?

**Answer.** No. For every N >= 16,

R_N >= (1/2000) (log log N)^(-1/2),

and R_N <= A (log log N)^(-1/2) with A = 2.6 * 10^9 (proved in `proof.md`, lemmas tested by the program). So the exact order of the risk is (log log N)^(-1/2). It is slower than every negative power of log N.

## Claims

1. For every M >= 1 there are two explicit kernels in the class whose autocorrelations agree exactly at lags 0, ..., M-1, differ by at most 2 s exp(-4n) at lags n >= M with s = 1/(95 Lambda^2), and whose L2 distance is at least 0.00345 Lambda^(-1/2), where Lambda = 4 + 4 log M. Complete monotonicity is exact and follows from a sign-change argument.
2. For every N >= 3, R_N >= 0.0016 (4 + 4 log ceil(log N / 8))^(-1/2). For N >= 16 this is at least (log log N)^(-1/2) / 2000. The bound holds for all estimators under the exact Gaussian law.
3. The answer to the question is No. For any C > 0, every N >= 16 with log N > (2000 C)^2 has R_N > C / log N.
4. Stability. There is an absolute constant A_2 such that, for log L >= 24, two kernels of the class whose autocorrelations differ by at most exp(-L) at lags 1, ..., L/2 have L2 distance at most A_2 (log L)^(-1/2). One can take A_2 = 2.5 * 10^9. (Proved in `proof.md`, lemmas tested by the program.)
5. R_N <= A (log log N)^(-1/2) for N >= 16, so the exact order is (log log N)^(-1/2). (Proved in `proof.md`, lemmas tested by the program.)

All claims are proved in `proof.md`. The program `verify.py` checks the exact identities, the constants of the lower bound, and tests every ingredient of the upper bound. Claims 4 and 5 rest on the written proof. The program tests their lemmas and the explicit constants, but it does not verify these two claims by itself. The answer No needs only Claims 1 to 3.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, a few seconds). It prints one line per claim and exits 0 only if all checks pass. Two negative controls are included. The saved output is `check_output.txt`.

`src/lower_explore.py` computes the pairs up to M = 20. `src/lp_modulus.py` is an independent numerical test of the rate by linear programming. Outputs are in `runs/`.

## Closest earlier results

- The proposal (issue 10317) proves R_N >= 0.00568 (log N)^(-3/2) for N >= e^43 and R_N -> 0 without a rate. It mentions (log N)^(-1/2) as a possible rate in a heuristic paragraph. The present lower bound is larger than all of these, and the upper bound is the first one with a rate.
- Two steps are taken from the proposal and are marked in the proof: the lower bound for |z + K^(z)| on a horizontal line, and the mass bound near rate zero.
- Pham Ngoc (arXiv:0705.1235) has logarithmic minimax rates for the Hausdorff moment problem. That is a related but different problem.
- Brown and Grabovsky (arXiv:2401.15178) show that completely monotone functions that agree on an interval to a given precision can differ freely to the left of it. The data there are values on an interval, without a Volterra equation or a statistical model.
- Hovsepyan (arXiv:2106.01471) bounds analytic continuation from finitely many points in a reproducing kernel Hilbert space. The setting differs from Claim 4, where the number of points grows with the precision.

## What stays open

The question is settled. The constant A is explicit but very large, so the upper bound is informative only for astronomically large N. The sharp constant in the rate is not known.
