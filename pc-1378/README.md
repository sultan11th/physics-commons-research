# PC-1378: the leakage bound holds for the period-three PXP orbit

**Result.** Let P = 3.552903116536988 be the return time of the TDVP state on the short period-three orbit through (theta_1, theta_2, theta_3) = (0.8355593941 pi, 0, 0.1923070610 pi). The angles themselves return modulo 2 pi after 2P.
For the initial state at this point the limit f_T = lim -log F_L(T)/L exists at T = P and at T = 2P, and f_T <= (int_0^T gamma dt)^2 in both cases.

| T | f_T, certified | (int_0^T gamma)^2, certified lower bound | floating-point values (f_T from a ring of 27 sites) |
|---|---|---|---|
| P | between 0.001247 and 0.004561 | 0.037072 | 0.003246 and 0.039241 |
| 2P | at most 0.014772 | 0.148289 | 0.005634 and 0.156963 |

The question is settled in the affirmative for this orbit under either reading of "period". The proof is computer assisted.

**Scope.** The initial state is the one at the crossing theta_2 = 0, the point that the problem names. arXiv:1905.08564 states its conjecture for any starting point on a trajectory. Other starting points on this orbit are not covered here and stay open.

**What was known.** The inequality and the size independence of f_T were known as numerical facts from exact diagonalization (arXiv:1905.08564, Fig. 6(a)). The proof and the existence of the limit are new.

## Claims

1. Closed forms of the projected flow and of the leakage: theta_j' = -[cos theta_(j-1) + sin theta_j sin theta_(j+1) cos theta_(j+1) d_(j+1)/d_j] and gamma^2 = (n_1 n_2 n_3/3)(1/d_1^2 + 1/d_2^2 + 1/d_3^2), with n_j the density of up sites and d_j = 1 - n_j.
2. The periodic orbit exists near the stated point. Its data and a lower bound of the leakage integral are certified with interval arithmetic.
3. The overlap on a ring of 3n sites is Tr K^n for a Hilbert-Schmidt operator K on histories of one site, and K^T = U K U for an explicit involution U. The proof is in `proof.md` (Lemmas 3 and 4). The checker only tests this claim numerically on small instances.
4. T = P: the limit exists and f_P <= 0.004561 < 0.037072.
5. T = 2P: the limit exists and f_2P <= 0.014772 < 0.148289.
6. The certified ranges agree with exact rings, and wrong inputs are rejected (negative controls).

## Reproduce

`python3 -I verify.py` (one core, about 5 minutes, up to about 1 GB of memory). It prints one line per claim and exits with 0 only if all pass. The recorded output is `check_output.txt`.

Requirements: Python 3 with numpy, scipy 1.16.3 and mpmath. The recorded run used Python 3.12.9, numpy 2.3.4, scipy 1.16.3 and mpmath 1.4.1. The scipy version matters, because the checker calls the private routine `scipy.sparse._sparsetools.csr_matvecs`, which another version may change.

Rigor model: the orbit and the leakage integral use interval arithmetic with outward rounding. The matrix elements use ordinary double precision (round to nearest, no directed rounding) with an a-priori error analysis (`proof.md`, Section 7). The largest error bound of an element is below 1e-5. The final criterion holds with margins 0.63 at P and 0.08 at 2P, evaluated in exact rational arithmetic with these error bounds included.

Independent check: all 1757 matrix elements used by the checker agree with a separate C++ program within their error bounds plus 1e-9 (`runs/cross_check.txt`).

## Files

- `proof.md`: full statement and proof, with the error analysis.
- `verify.py`: self-contained checker. It has interval arithmetic for the orbit, matrix elements with running error bounds, and exact rational arithmetic for the final inequalities.
- `src/chain.cpp`: independent C++ evaluation of the same matrix elements (floating point). `src/cross_check.py`: compares every matrix element used by the checker with it (output in `runs/cross_check.txt`). `src/test_lemmas.py`: extra random tests of the interval functions, of the eigenvalue lemma and of the closed forms.
- `sources.md`, `log.md`, `result.json`.

## Closest earlier result and what is new

arXiv:1905.08564 poses the bound (Eq. 12) and calls its extension to the thermodynamic limit a conjecture. Its Appendix C.2 proves sqrt(F) >= 1 - I_T^2/2 at finite size, which says nothing for large L. Fig. 6(a) of that paper already shows by exact diagonalization that the leakage bounds f_T from above for this orbit and its deformations (parameter mu_3, with the PXP model at mu_3 = 0), and that f_T does not depend on the system size for mu_3 in [-0.6, 0.4]. That is numerical evidence at finite size, not a proof. New here are the proof of the inequality in the thermodynamic limit for this orbit, the existence of the limit, the closed form of gamma, and the certified orbit.

## What stays open

The inequality for other initial points on this orbit (see Scope above), the inequality for other periodic orbits, and a proof without a computer.
