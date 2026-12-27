# There is no uniform floor on the gravitational power of non-self-intersecting string loops

Problem PC-91161 (proposal issue #10343).

**Answer to the question: no.** We construct smooth closed loops $`(A_K,B_K)`$ of length one, in the center-of-mass frame, that are embedded at every time and satisfy $`\Gamma(A_K,B_K)\le C_P K^{-P}`$ for every $`P`$. This disproves the positive-floor conjecture of Casper and Allen (1995) in the setting of the problem (prescribed Nambu-Goto motion, leading order, no backreaction).

**This is an existence theorem for large $`K`$.** $`K_0`$, $`n`$, $`\kappa`$, $`\delta`$ and $`C_P`$ come from compactness and are not computed. No loop with a computed $`\Gamma`$ below 39 is given. The theorem rests on the proof in `proof.md` and cannot be confirmed by running a program. At moderate $`K`$ the total power is large, see below.

## Construction

$`B`$ is a small figure eight repeated $`nM`$ times. $`A`$ is a small closed curve repeated $`N`$ times plus a slow closed drift of size about $`1/K`$. The frequencies satisfy $`M/N=1-\frac1{2K}`$ with $`N=2K^4`$. The drift separates the strands. The nearly equal frequencies share no low harmonic. The tangent images of $`A`$ and $`B`$ are disjoint, which makes the high harmonics small for large $`K`$.

The small power is not a small-source effect. Winding a loop $`L`$ times multiplies $`\Gamma`$ by $`L^2`$, so fast repetition alone raises the power. It falls here because the two profiles share no strong harmonic.

## Claims

1. For every drift direction there is a closed unit-speed profile whose light-cone velocity runs once around the convex hull of the velocities of $`B`$ (Lemmas 1 to 3).
2. The limiting local problem has no matching chords (Lemmas 4 and 5).
3. For large $`K`$ the loops are closed, of unit speed and injective in $`\sigma`$ for every $`t`$ (Theorem A).
4. The harmonics $`j=lnM`$ with $`ln\le K`$ of $`A`$ are smaller than any power of $`1/K`$ (Lemma 6).
5. The total power satisfies $`\Gamma\le C_PK^{-P}`$ for every $`P`$ (Lemma 7, Theorem B).
6. There is no uniform floor. There is also no floor of the form $`c\cdot\min(\mathrm{diam}A,\mathrm{diam}B)^Q`$ for any $`Q`$. The loops have no kinks and no cusps (Corollary).

All six claims are proved in `proof.md`. The proof does not use the computer.

## Reproduce

`python3 -I verify.py` (about 2 minutes on one core, needs numpy and scipy). It tests the claims on samples and contains negative controls. All samples have $`n=3`$, $`\kappa=0.6`$, $`\delta=0.25`$ and moderate $`K`$. The embedded loops of claim 3 have $`N=80K`$ ($`K=12,20`$). Claim 4 uses $`K=12`$ and $`N=2Kq`$ with $`q=10`$ to $`80`$. Claims 5 and 6 use $`N=240`$ and $`N=40K`$. None of them has $`N=2K^4`$ as in the proof. Lines marked exact use fractions. The other lines are floating point tests on samples and are not certificates. The saved output is `check_output.txt`. `python3 -I src/direct_test.py . 12 10 1` searches for self-contacts in space without the chord criterion (last argument 0 removes the drift and gives crossings). Exploratory programs are in `src/`, their logs in `runs/`.

## What is new

The closest earlier result is the note of Zhang and Cui that accompanies the proposal. It has low-power loops from high repetition and disjoint tangent images, it proves that those loops cross themselves, and it leaves the embedded case open. New here: the slow drift with frequency ratio $`1-\frac1{2K}`$, the reduction to planar curves and the convex hull argument for injectivity, and the power bound for this embedded family.

## What stays open

- Explicit constants, and one explicit loop with a certified $`\Gamma`$ below 39. In the samples with $`K=12`$ and $`K=24`$ the harmonics with $`ln\le K`$ carry power below 1 for $`q\ge20`$ (about 8 for $`q=10`$), but the resonant ones just above carry thousands (`src/total_power.py`, `runs/total_power.log`, partial sums over sampled directions). So these samples are not low-power loops. The proof needs much larger $`K`$.
- Both diameters tend to 0 in the family. The best floor as a function of the diameters is not determined.
- Backreaction, and whether such loops can form, are not treated.
