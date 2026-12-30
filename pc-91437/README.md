# Three drag peaks from two bed harmonics at uniform water pressure

**Answer: yes.** For the bed $`b(x)=\cos 2x+c\cos x+s\sin x`$ with $`c=-3\cdot10^{-6}`$ and $`s=1/2`$ the drag curve has three separated peaks.
The following bounds are proved with a computer-assisted proof.

| | inverse speed $`e`$ | proved bound for the drag $`D(e)`$ | computed value (approximate) |
|---|---|---|---|
| peak 1 | 0.00001715 | > 0.000293 | 0.00029370 |
| dip 1 | 0.0000172 | < 0.000222 | 0.00022137 |
| peak 2 | 0.0149 | > 0.18115 | 0.18115060 |
| dip 2 | 0.015 | < 0.181147 | 0.18114651 |
| peak 3 | 1.4 | > 1.7 | 1.70102015 |

So $`D(e_1)\gt D(e_2)\lt D(e_3)\gt D(e_4)\lt D(e_5)`$, which is the five-level test of the question. The effect is not tied to one bed. We also prove that three peaks
occur for all beds with $`-c_0\lt c\lt 0`$ and $`|s-1/2|\lt \sigma_0`$, for some $`c_0,\sigma_0\gt 0`$ (no values given).

**Size of the effect.** The second dip is very shallow. It is about 4e-6 deep at a drag of 0.18. The first peak is at extremely high speed and its drag is small.
The result answers the mathematical question. It does not say that three peaks are visible on a real glacier bed.

## Idea

1. A new stability bound (Theorem 1). If an explicit probability measure satisfies the roof inequality up to an error $`\varepsilon`$, then its drag differs from the
   true drag by at most $`2(3M^2\varepsilon)^{1/3}`$, where $`M`$ measures the smoothness of its roof slope. The proof is short and uses only that $`G`$ is odd.
2. Explicit two-contact measures with $`\varepsilon\le10^{-34}`$ at each speed. So the true drag is known up to $`10^{-8}`$.
3. Mechanism. Two summits have nearly equal height. For $`c\lt 0`$ the higher one carries all the load as $`e\to0`$. The roof bends under this load and favours the
   other summit by an amount proportional to $`e`$. The load moves across at $`e`$ near $`5.73|c|`$, and the drag drops to about one half on the way. This gives the first dip.
   Later the lost summit is touched again, which gives the second dip.

## Claims

1. For eight explicit measures (five speeds at $`c=-3\cdot10^{-6}`$, three at $`c=0`$, always $`s=1/2`$) the sign test of Lemma 3 holds and the gap error is $`\varepsilon\le10^{-34}`$.
2. For all eight, the bound of Theorem 1 for the distance between true and explicit drag is at most $`10^{-8}`$.
3. The five levels in the table hold at $`c=-3\cdot10^{-6}`$, $`s=1/2`$.
4. The same five levels hold for every bed with $`|c+3\cdot10^{-6}|+|s-1/2|\le10^{-32}`$.
5. At $`c=0`$, $`s=1/2`$: $`D(0.01495)\gt 0.181396`$, $`D(0.01502)\lt 0.181395`$, $`D(1.4)\gt 1.7`$. With the written proof (Section 6) this gives three peaks for all
   $`-c_0\lt c\lt 0`$, $`|s-1/2|\lt \sigma_0`$.
6. Numerical cross-check, not used in the proof: direct integration of the density against $`1`$, $`b'`$ and the kernel $`G`$ agrees with the explicit formulas.

Claims 1 to 5 combine the interval computation with the lemmas in `proof.md`. The program tests the numbers. The lemmas are proved in writing.

## Reproduce

`python3 -I verify.py` from this folder. It needs mpmath only and takes about 90 seconds on one core. `--jobs 10` runs the ten tasks in parallel and gives the same output.
It includes three negative controls. The saved output is `check_output.txt`.

Files: `proof.md` (full proof), `certificate.json` (contact positions and widths), `src/solve.py` and `src/refine.py` (how the certificate was found),
`src/audit_lp.py` and `src/audit_uniform.py` (independent linear programs on grids), `src/small_c.py` (load transfer at small $`c`$), `src/perturbation.py` (test of Theorem 1), `src/ivexp_test.py` (test of the library exponential),
`runs/` (their output).

The grid programs converge to 1.7010 at $`e=1.4`$. At three of the four small speeds (0.00001715, 0.0000172, 0.015) the true value lies
in the range that they give, but the range is wide. The speed 0.0149 was not run. They cannot resolve the second dip. That dip rests on the interval proof.

## Relation to earlier work

- **Closest earlier result for this family.** Zhang and Cui (note to the proposal, issue 14177) proved uniqueness, at most two cavities, and two peaks, both by finite
  certificates and by a load-transfer limit at $`s=0`$. They found no third peak and write "We do not resolve the three-peak test".
- **Closest earlier result outside the family.** Schoof (Proc. R. Soc. A 461, 2005, eq. 5.2 and Fig. 5) computed drag curves for beds with two harmonics of wavenumber ratio 11
  at one cavity pressure. In his words the curves in panels (a) and (b) "consist essentially of two humps", and the second has "an uneven appearance" that is "due to changes
  in the number of cavities". He does not count local maxima. Our own reading of the printed figure by eye is that panel (a) has more than three local maxima.
  So several peaks with two harmonics were probably already visible in a computation in 2005. He gives no proof and does not treat ratio 2. In our problem
  at most two cavities can exist (Zhang and Cui, Section 5), so his mechanism of many changes in the number of cavities is not available.
- Schoof (The Cryosphere 17, 2023, eq. 11 and Fig. 8) plots the drag for the fully permeable bed $`\sin x+\sin2x`$. The text does not state a number of maxima. Read by eye, the curve has one.
- New here: a proof of three peaks for harmonics 1 and 2, the stability bound of Theorem 1, the load transfer with bias for $`s\ne0`$, and three peaks on a whole region of beds.

## What stays open

The largest possible number of peaks for this family, values for $`c_0`$ and $`\sigma_0`$, and whether three peaks of clearly visible size occur for some $`c,s`$.
