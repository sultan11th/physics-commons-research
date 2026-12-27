# One coherent Maxwell field reaches the spherical dark-trap bound to relative order R^(-2/3), and this order is exact

Problem PC-91147, proposed in issue #10160. The question asks whether finite C, R0 exist with 1 - B(R)/U(R) <= C R^(-2/3) for every real R >= R0. **The answer is yes.** The logarithm in the earlier bound is not needed. The full proof is in `proof.md`.

## Claims

1. **Yes.** There are finite C, R0 with 1 - B(R)/U(R) <= C R^(-2/3) for every real R >= R0 (Theorem 1). Changes of the maximizing degree are covered, because the construction uses a real order nu(R) that maximizes |J_mu(R)|.
2. The spectra are explicit, exactly transverse and exactly dark at the origin. An electric wave with phase nu arccos(x) and a magnetic wave with phase nu theta are glued by cos(theta) and sin(theta), smoothed near the four focal points. Their multipole output formula is exact (Lemma 3).
3. limsup R^(2/3) (1 - B/U) <= (35/24) 2^(2/3) |a_1'| < 2.3585, where a_1' is the first zero of Ai' (Theorem 2). So any C >= 2.3585 works for large R.
4. The order is exact. There is c > 0 such that every transverse field of unit input power has relative deficit at least c R^(-2/3) for large R, with no restriction on angular orders (Theorem 3).

## What was known

Zhang and Cui (repository dark-sphere-bound, version d3c7a46) proved 0 < 1 - B/U <= C' R^(-2/3) log R, and a logarithmic lower bound for fields with little power at large |m| about some axis. They state that the general answer is unknown to them. Claims 1, 3 and 4 go beyond this. The analytic tools used here are standard.

## Reproduce

`cd out && python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 12 seconds, one core). Output is stored in `check_output.txt`.

**What the program does and does not show.** Theorems 1, 2 and 3 are proved in `proof.md`. The program checks their ingredients, and a `PASS` line means only that. It checks the contour inequality and the constant (intervals and exact integration), the spin ladder and the singular kernels (exact arithmetic), the output formula (direct plane-wave integration at R = 14), and fields on grids or sample points. Each claim has a negative control. Theorem 3 rests on a compactness argument that no program checks from end to end.

## Limits of the numerics

- No statement is made for any given finite R. R0 is not computed and may be very large, because the proof uses up to twelve derivatives of cutoffs with transition width 1/16.
- The theorems use fields that are smoothed near the four focal points. For smoothed waves the program compares the output with the expansion that the proof derives (Corollary 6). With smoothing width 0.45 the largest deviation of the scaled deficit from the prediction is 14.8, 8.5, 4.7, 2.0, 1.2 at R = 400, 1600, 6400, 25600, 51200. With width 0.25 it falls from 33.5 to 10.7 over the same radii. With width 0.12 it is still 22.3 at R = 102400. So the asymptotic regime starts late, and later for sharper cutoffs. The scaled deficits of these waves tend to large values (about 30 to 45). The much smaller constant 2.3585 needs the correction terms of Theorem 2 and shrinking cutoffs.
- The field without smoothing is evaluated only as an illustration. Its scaled deficit has grid maxima 3.79, 4.63, 4.68, 5.40 at R = 50, 100, 200, 280.5. These rise with R. We do not claim that this field has a bounded scaled deficit.
- At moderate R better fields are known. The certificate B/U >= 0.9045 of Zhang and Cui at R = 192 means a scaled deficit of at most 3.18, which is better than the grid maximum 4.68 of the field evaluated here at R = 200.
- All grid and sample maxima are observations, not certificates.
- As a plausibility test of Theorem 3, a search over fields made of two neighbouring magnetic degrees (2 to 25) looked for a constant squared norm. The smallest relative variance found was 0.037, at degrees 2 and 3, and it was larger for higher degrees. This is the best found in a search, not a proven minimum.

## Files

- `proof.md`: statements and full proofs.
- `verify.py`, `check_output.txt`: checks and their output.
- `src/`: scripts for larger runs. `field.py` (field without smoothing), `smooth.py` and `smooth_large.py` (smoothed fields), `pairs.py` (search for constant norm), `kernel.py` and `kernel_check.py` (kernels).
- `runs/`: `field.log`, `smooth.log`, `smooth_large.log`, `pairs.log`.
- `sources.md`, `log.md`, `result.json`.

## What stays open

The sharp constant is open. The numbers R0, R1 and c are not explicit (c comes from a compactness argument).
