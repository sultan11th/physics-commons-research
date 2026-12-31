# PC-91420. Yes: the logarithm is necessary for every point-mass lens

**Result.** There are absolute constants $`c\gt 0`$ and $`N_0`$ such that for every lens of $`N\ge N_0`$ distinct positive point masses of total mass one, at any positions and with any mass ratios, the area of the sources with total magnification at least two is at most $`2\pi-c\sqrt{\log N/N}`$. Hence $`\liminf_{N\to\infty}\sqrt{N/\log N}\,D_N\gt 0`$. With the known polygon upper bound, $`D_N`$ has exact order $`\sqrt{\log N/N}`$.

This answers problem PC-91420 (proposed in issue #14057), the question at the end of Section 1 of the note of Zhang and Cui: "Is $`\liminf_{N\to\infty}\sqrt{N/\log N}\,D_N\gt 0`$? A positive answer would make the polygon construction optimal in order."

The proof is complete and unconditional. The constant $`c`$ is not computed, because two lemmas use compactness. The proof has not been refereed.

## Claims

1. **Theorem.** $`D_N\ge c\sqrt{\log N/N}`$ for all $`N\ge N_0`$. Proved in `proof.md`. The program checks only the bookkeeping of exponents.
2. **Many sources with two positive images (Lemmas 1 to 4).** Two equal global minima of the Fermat potential at distance $`e`$ give a source disk of radius $`c_1e`$ with at least two positive images, or a loss of at least $`c_2e^2`$. Near any good disk reached from the first minimum all sources have two positive images. Proved. The program checks identity (3.1) exactly and Lemma 1 at computed minima.
3. **Propagation (Lemma 5).** If the lens map is close to a translation on a disk of radius $`r`$, and negative images of sources with two positive images carry little shear nearby, then it is close to a translation on the disk of radius $`2r`$. No bound on the nearby mass is needed. Proved. The program checks the identities (3.2) and (3.6).
4. **Counting and weights (Lemmas 8 and 9).** The shear energy on the images of a small source disk is at most $`Cr^2(k+1+j)`$, and a Cauchy–Schwarz step with weights $`1/r`$ adds up all scales. Proved. The program checks the pointwise identity and the weights.
5. **Gain at every scale (Proposition 7).** At each of about $`\frac1{16}\log_4N`$ scales $`r`$ there are at least $`c_3e/r`$ disjoint disks where negative images carry shear at least $`c_0r^2`$. Proved. The program shows this in an experiment with a periodic wall, where the gain divided by $`r^2`$ stays between 0.02 and 0.08 for $`r`$ from 4 to 256 star spacings. All images are counted by integration on a grid. The values are approximate and are not part of the proof.

## How the logarithm arises

Earlier work bounds the area $`M`$ of negative images below by $`c\log N/(N\Delta)`$, where $`\Delta`$ is the deficit. It could not bound $`M`$ by $`C\Delta`$, because sources with one positive image and magnification at least two may hide negative images at no cost. Here only negative images of sources with two or more positive images are counted. Their full area is at most $`\Delta`$. They are found at every scale between $`N^{-1/16}e`$ and $`e`$ next to the walls of stars.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, a few seconds). It prints one line per claim and exits 0 only if all pass. Each group has a negative control. The saved output is `check_output.txt`. The program does not verify the theorem, which rests on `proof.md`.

`python3 -I src/polygon_rays.py 64 256 1024 4096 16384` is an independent ray-shooting experiment for regular polygons. It gave $`\Delta\sqrt{N/\log N}`$ between 10.2 and 11.7 (`runs/polygon_rays.txt`). These are approximate values without error bounds. They lie above $`2\sqrt2\pi\approx8.89`$, the limit of the proved polygon upper bound, and they show no convergence to it in this range (the value at $`N=16384`$ is the largest). They only show that the claimed order is plausible and must not be read as an estimate of a constant.

## Closest earlier results

- Zhang and Cui: $`c/\sqrt N\le D_N\le(2\sqrt2\pi+o(1))\sqrt{\log N/N}`$.
- Issue #14713 (gitchw): better constants, $`N\Delta M\ge16e^{-6}\log(1+\pi/M)`$, the first moment bound and the growing disks used here in Sections 1 and 6.
- Issue #15393 (Zequn Xie): the logarithm for poles on graphs with $`1+\mathrm{Lip}=N^{o(1)}`$, which includes all collinear lenses.

New here is the logarithm for all planar positions and masses.

## Open

An explicit constant $`c`$, the value of the liminf, and whether regular polygons are asymptotically optimal.
