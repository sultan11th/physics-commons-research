# 3+1 fermions with point interactions: unstable at m = 0.0744, above the 2+1 threshold 0.0735, and stable for every m >= 0.08

Three identical fermions of mass 1 and one particle of mass m, with the quadratic form F_alpha of Moser and Seiringer (arXiv:1609.08342, N = 3).

**Result.** The system is stable for every m >= 2/25 (mass ratio at most 12.5). It is unstable for every m <= 93/1250 = 0.0744 (mass ratio at least 13.4409). So the critical mass satisfies 0.0744 <= m_c(3+1) <= 0.08. It lies strictly above the 2+1 critical mass, which is between 0.0734 and 0.0735.

This answers milestone 2 of the problem and the second alternative of milestone 3. It also contains milestone 1.

New beyond the earlier public result #5338 (m >= 1/10, which has priority for the task m = 0.1): stability for 0.08 <= m < 0.1, and the whole instability part.

## Claims

1. The algebraic identities, the positivity of the comparison kernel and the majorant of 1/f hold for the stated partition of the diagonal at m = 2/25.
2. T_off >= -0.998 T_diag at m = 2/25, for all mu > 0 and all antisymmetric charges. All angular momenta are included.
3. For every m >= 2/25 and every real alpha, F_alpha is closed and bounded below, with F_alpha(u) >= -(250 alpha/pi^2)^2 |u|^2 for alpha < 0.
4. At m = 93/1250 there is a charge with angular momentum 1 and even parity for which -T_off >= 1.002 T_diag at mu = 0. So F_alpha is unbounded below for every m <= 0.0744 and every alpha.
5. The 2+1 system is stable at m = 0.0735 and at m = 0.0744. So m_c(3+1) > m_c(2+1).
6. Three negative controls are rejected: a too small constant, a damaged certificate, and the trial charge at a stable mass.

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy only and takes 3 to 4 minutes on one core of a busy machine. The saved output is `check_output.txt`.

- `proof.md`: full statements and proofs. Claims 1, 2 and 4 use the computation, and the error bounds are proved there.
- `cert_stability.json`: the two positive functions for claim 2. `cert_instability.json`: the trial charge for claim 4.
- The large sums are computed with directed (outward) rounding, the majorant with interval arithmetic. The machine must support directed rounding (x86-64 or arm64 with a C library that has fesetround), otherwise the program stops with an error.
- `python3 -I src/audit.py` from this folder compares every error bound in the code with true errors (about 1 minute). It is a test of the code, not part of the proof.
- The verifier does not search. It evaluates the inequalities for these files with proved error bounds.
- `src/`: programs that produced the files (`stage1.py` and `stage4.py` for the partition, `make_cert.py`, `make_trial.py`) and an independent spot check (`spot_check.py`). `runs/`: a few raw results.

## Closest earlier results

- Public issue #5338 on this problem, posted the same day before this work started: stability for every m >= 1/10. New here beyond it: stability for 0.08 <= m < 0.1, and the whole instability part.
- arXiv:1201.5740, Theorem 2.2: stability for m > 0.18897 at N = 3. Issues #3286 and #3324 on PC-4071: m >= 5/18 and m >= 2/9 for all N.
- Instability was proved before only below the 2+1 threshold 0.0735 (arXiv:1609.08342, Section 2.1). The four-body instability up to m = 0.0747 was known numerically (arXiv:1006.4720).

## What stays open

The interval 0.0744 < m < 0.08. The first alternative of milestone 3 (stability for every m > 0.0750) is not proved. Numerical work puts the threshold at 0.0747.

## The gap this addresses, in the words of the literature

arXiv:1201.5740, after Theorem 2.3: "When N>2 the problem remains open: no rigorous result is available for m*(2)<m<m*(N)." Here m*(2) is about 0.0735 and m*(3) is about 0.189. The present result settles N = 3 in this gap except for 0.0744 < m < 0.08.

A later sentence in J. Phys. A 49 (2016) 105301 (seen only in search and page summaries) says that the 3+1 system is rigorously known to be stable at least for the mass ratios of the 2+1 system, citing its reference [22], which could not be identified (an open copy exists in the SISSA repository, but its server certificate had expired). Taken literally it contradicts claims 4 and 5 for mass ratios between 13.4409 and about 13.607. The theorems of arXiv:1201.5740 do not support it.
