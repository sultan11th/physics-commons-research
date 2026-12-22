# PC-90594, lower side: certified binding at nu_0 = 2.3354, so C* >= 1.1677

The Pekar-Tomasevich bipolaron binds at U/alpha = 2.3354. This is proved with a two-sided enclosure of the Pekar energy e_P and a correlated-Gaussian trial
function, both in exact integer ball arithmetic. This is a full answer to the lower side of the task only. The statement accepts either side as an answer, and the upper side is not treated. The result passes both lower-side milestones of the problem (2.3 and 2.33). The previous proved value was 2.21.

## Claims
1. The rescaled Pekar ground state has u(0) = s* with 1.088637079429044995767 < s* <= 1.088637079429044995773.
2. -0.108512805228097327 <= e_P <= -0.108512805228097326.
3. f(2.3354) <= -0.217027940894 (explicit trial function with 106 symmetrized Gaussians).
4. f(2.3354) < 2 e_P, with margin at least 0.0000023304. So nu_PT > 2.3354 and C* >= 1.1677. The step to C* uses binding for large alpha only.
5. The binding energy 2 e_P - f(nu) is at least 0.0054 at nu = 2.3 and at least 0.00082 at nu = 2.33.

## Reproduce
`cd out && python3 -I verify.py` (standard library only, about 2 seconds). It reads `certificate.json`, does not rerun any search, prints one line per claim and five
controls, and exits 0 only if everything passes. Each claim is tested at exactly the digits stated above. `check_output.txt` is the saved output.

- `proof.md`: full argument.
- `src/opt.py`, `src/make_cert.py`, `src/locate.py`: the floating-point searches that produced the certificate. Not part of the proof.
- `src/pekar.py`: development copy of the shooting code in `verify.py`.
- `src/crosscheck.py`: independent floating-point check. scipy shooting gives e_P = -0.10851280523. The direct double sum for D(rho,rho) gives P = -0.2170279409.
- `src/aniso.py`: test of axially deformed trial functions (inconclusive).

## Closest earlier results
- nu_0 = 2.21 and e_P >= -0.114454 (check of the problem proposal, Physics Commons issue #4194). New here: 2.3354, and e_P enclosed to 1e-18.
- The numerical ratio of about 2.3 to 2.335 was known without proof (cited in arXiv:1106.0729, and the pilot in the problem entry). New here is the proof, not the size of the number.
- Issue #4970 (unreviewed) treats the upper side only. It does not overlap with this result.

## Open
The exact threshold, any upper bound near it, possible symmetry breaking near the threshold, and an explicit alpha beyond which binding holds.
