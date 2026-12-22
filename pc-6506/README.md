# PC-6506: five phases for all steep Mie pairs

**Result.** For all real exponents n > m >= M the fixed-covolume minimizer runs through at least five Bravais phases as V grows:
FCC, body-centred orthorhombic (BCO), body-centred tetragonal (BCT), base-centred monoclinic (mC), simple hexagonal (SH).
The minimizer is determined and unique at every V > 0 outside arbitrarily small windows at three covolumes, 1/sqrt2, 3/4 and sqrt3/2.
M depends only on the window size (and on t1 in claim 2). There is no condition on n/m or n-m. So the conjectured sequence FCC to SH
(Conjecture 1 quoted in arXiv:2611.19696) and the (12,6) sequence FCC, BCT, SH both fail for every steep pair.

**Limits of the theorem.** M is not computed, so claims 1 to 4 say nothing about any explicit pair. Example: at (96,48) and V = 0.72 a floating-point search finds
FCC (energy -5.621777), not BCO, although 0.72 lies between 1/sqrt2 and 3/4. This does not contradict claim 2, because 0.72 can lie in the window near 1/sqrt2 for this pair.
At V = 0.74 the search finds BCO.

## Claims

1. Steep pairs: FCC is the unique minimizer for every V <= 1/sqrt2.
2. Steep pairs: exactly BCO on [1/sqrt2+eps, 3/4-eps] (this part is issue #4944, proved again), and exactly BCT at V = (3/4)exp(t/n) for t in [t1, 1/100], any fixed t1 > 0. The proved BCT range is narrow. Its length is below 0.0076/n, for example below 0.00008 at n = 96. How far the phase extends beyond it is not proved.
3. Steep pairs: exactly mC (group of order 4) on [3/4+eps, sqrt3/2-eps].
4. Steep pairs: SH for every V >= sqrt3/2+eps, up to infinity. For large V this rests on Lemma 10 of `proof.md` alone, since the dependence on the layer shift is below double precision there. `verify.py` tests the lemma with 60 digits at V = 1.3 and V = 3.
5. Certified by computation (exact rationals and outward-rounded interval arithmetic): at (24,12) for every V in [0.872, 0.888], and at (48,24) for every V in [0.8035, 0.8645], no FCC, BCT or SH lattice is a minimizer. An explicit monoclinic lattice is strictly better.
6. There is a neighbourhood of (12,6) where BCT is the unique minimizer for every V in [1.069, 1.071]. This uses Theorem 1.1 and Lemma 5.5 of arXiv:2611.19696. It is the statement in the problem's checker scope, proved on paper and not in Lean.

Claims 1 to 4 and 6 are proved in `proof.md`. `verify.py` checks the exact algebra behind them and compares claims 1 to 4 with a floating-point global search at
(96,48). That comparison is an illustration, not part of the proof. Claim 5 is the certificate check.

## Reproduce

`python3 -I verify.py` in this folder (numpy, scipy, sympy, mpmath, about three minutes on one core). An optional number of processes can be added, `python3 -I verify.py 8`. Output: `check_output.txt`.
The certificate `certificate.json` was built with `python3 -I src/make_cert.py FOLDER`. The check does not rerun that search. It includes two negative controls.

## Closest earlier results

- Issue #4944: BCO on compact parts of (1/sqrt2, 3/4) for large m. New here: FCC, BCT, mC and SH regions, so all V outside small windows, and explicit pairs.
- Luo and Wei, arXiv:2611.19696: full diagram at (12,6). New here: other pairs.
- Betermin, Samaj and Travenec, arXiv:2107.14020: numerics for m = 4, 5, 6 that show FCC then SH among lattices.

- The step from V = 1/sqrt2 to smaller V in claim 1 is the known ratio argument of Bétermin, arXiv:2104.09795, Section 3.1 (2D), and of arXiv:2611.19696, eq. (1.9).
- Bétermin and Petrache, arXiv:1806.02233, Proposition 5.6, is the closest earlier use of the contact-counting limit. It has free density and gives the lattice with the optimal kissing number. Here the covolume is fixed.

## Open

- A numerical value of M. The exact transition covolumes and the number of transitions inside the three windows.
- The global minimizer at (24,12) and (48,24). A search suggests mC. This is not proved.
- Independent reading: the constants of Section 7 of `proof.md` (BCT) were recomputed by program, and a second session then rechecked the
  steps of that section and found no error. No person has refereed the proof.
- Moderate and soft pairs away from (12,6).
