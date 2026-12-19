# PC-90263: certified per-target lower bounds and shorter Fibonacci braid words

## Result

- Lower bounds. No braid word of length at most 66 (reduced or not) reaches projective error at most 1e-8 for any of
  the 8 targets. No word of length at most 77 reaches 1e-10. So L*_i >= 67 at 1e-8 and L*_i >= 78 at 1e-10 for every
  target. The counting bound in the problem is about 50 and about 63.
- Scope. For X these bounds are weaker than issue #3917, which claims L*_X >= 91 at 1e-8 and >= 115 at 1e-10 (X only,
  open and not yet reviewed when this was written). The new lower bounds are those for the other seven targets H, T,
  Rz_pi_3, R_phi, Ry_pi_4, H_T and U_euler. We found no earlier per-target lower bound for them (issues #2451, #2715,
  #2734, #3917, and the papers in `sources.md`).
- New words at eps <= 1e-8 (certified with 60-digit interval arithmetic): H_T 84, U_euler 83, R_phi 86,
  Ry_pi_4 88, H 92 letters. The best public words have 127, 129, 139, 140 and 144 letters (issues #2715, #2734).
  With the public words for T (90), X (110) and Rz_pi_3 (93), the total over the 8 targets at 1e-8 drops from 972
  (best public word per target: 144+90+110+93+139+140+127+129) to 726 and the maximum from 144 to 110.

Method in one line: the Galois map omega -> omega^3 turns the braid group into a Fuchsian group acting on the hyperbolic
disk. Every generator moves one fixed point by exactly d0 (sinh(d0/2) = 1/(2 sqrt(phi))), so a word of length L has
conjugate entries at most cosh(r + L d0/2). This turns "short word close to the target" into a finite lattice problem in
Z[omega], which is solved completely by exact enumeration and an exact join on the norm equation |a|^2 + tau|c|^2 = 1.
The same enumeration at larger L yields exact unitaries close to the target, and a beam search writes them as short words.
The embedding and the per-letter rate e^(d0/2) = sqrt(1 + 1/(4 phi)) + 1/(2 sqrt(phi)) = 1.4675563 are also used in #3917
(operator-norm form). Lemma 3 in `proof.md` is an independent derivation of that rate, not the new ingredient. What is new
is the use of a complete certified enumeration with the exact norm-equation join for Fibonacci braids (the general
enumeration method is that of arXiv:2510.05816 for Clifford+T), the resulting bounds for the seven targets above, and
the five shorter words.

## Claims (all checked by `verify.py`)

1. Exact generator identities and the displacement lemma: every generator moves p by exactly d0, and on all 16704
   elements of word length <= 12 the bounds |g(a)| <= N_L, sqrt(phi)|g(c)| <= sinh(r + L d0/2), d(p,Wp) <= L d0 hold.
2. The lattice enumerator is complete: it agrees with brute force on three windows, and exact 30-letter words used as
   targets are found by the join (positive control, the emptiness test fails on them as it must). A second, independent
   enumerator (basis 1, omega^3, exact integer fixed point at scale 2^200) confirms it in the extreme-skew regime. On two
   full-size lists of H (about 1.44e7 points each, 1e-8 L=66 and 1e-10 L=78) no row of the primary list is short, and the
   totals differ only by 2 margin points. On a list with skew 5e21 (31,041 points) the point sets agree. Negative
   control: a 0.1 percent wider window shows points the primary list lacks.
3. eps <= 1e-8: for all 8 targets, no word of length <= 66 reaches the tolerance. b_i = 67. The only two exact pairs in
   the search window (H_T and U_euler) are excluded by the displacement of p (69.15 and 66.24 letters needed).
4. eps <= 1e-10: for all 8 targets, no word of length <= 77 reaches the tolerance. b_i = 78. All 16 joins are empty.
5. The five words in `words.json` are reduced and have certified error below 1e-8. Negative control: changing one letter
   pushes the error above 1e-8.

The proof of the lemmas is in `proof.md`. Claims 3 and 4 are the complete computation, redone by `verify.py`.

## Reproduce

    python3 -I verify.py

Run it from the folder that holds `verify.py` (`out/` here, `submission/` after release). It reads
`certificate.json`, `words.json` and `data/targets.json` from that folder.

It needs Python 3 with numpy and mpmath. It runs on one core. Measured: 449 s (7 min 29 s) while the machine had a load
average of about 180 from other jobs. It prints one `CLAIM n: PASS/FAIL` line per claim and exits 0 only if all pass.
Its output is saved in `check_output.txt`.

Certified word errors (Claim 5, upper ends rounded outward): H 92 letters <= 9.09e-9, R_phi 86 <= 9.27e-9,
Ry_pi_4 88 <= 6.10e-9, H_T 84 <= 4.81e-9, U_euler 83 <= 3.15e-9.
The search code is in `src/` (`scan.py` for the joins, `synth_all.py` for the words, `make_cert.py` for
`certificate.json` and `words.json`). Raw scan results are in `runs/`.

## What stays open

- The exact minima. At 1e-8: 67 <= L*_i <= (92, 90, 110, 93, 86, 88, 84, 83) for (H, T, X, Rz_pi_3, R_phi,
  Ry_pi_4, H_T, U_euler). At 1e-10: 78 <= L*_i <= (266, 113, 144, 110, 270, 278, 269, 256). For X the lower ends
  would be 91 and 115 if the claim of #3917 holds.
- Search evidence beyond the certified levels (not rechecked by verify.py, it would take hours on one core): at 1e-8 the
  targets X and Rz_pi_3 have no exact pair up to L = 70, and H, T, R_phi, Ry_pi_4 none up to L = 68. At 1e-10 all joins
  are empty up to L = 80.
- No new words at 1e-10 (the exact pairs there need L about 86, beyond this session's enumeration).
- The words are the best found by a beam search, not proved optimal.

## Closest earlier results

- Issue #3917 (open, not yet reviewed when this was written) is the closest earlier result. It claims L*_X >= 91 at 1e-8
  and >= 115 at 1e-10 for X only, with rational certificates, using the same embedding and per-letter rate. For X it is
  stronger than this result. This result adds bounds for the seven other targets, a certified method that covers all
  targets at once, and five shorter words.
- Counting bound in the problem statement (about 50 and about 63, worst case).
- KBS, arXiv:1310.4150, Sec. III: circuit length bounds the Gauss complexity, with a growth factor of about 12.5 per
  F T^k step. Lemma 3 here is a per-letter version for braid words (the same rate as in #3917), used for a complete
  certified search.
- arXiv:2610.37552, Lemma 3.2: the same Galois-conjugate growth idea (constant 2.89 per letter) for two-qubit leakage,
  not for single-qubit word length.
- Accepted issues #2715 and #2734 (best public words). This result shortens five of the eight words at 1e-8.
