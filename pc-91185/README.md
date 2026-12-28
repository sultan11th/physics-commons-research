# The logarithmic spin ceiling is sharp for spin from rest

**Answer.** Yes. For the planar spin-orbit equation with torque coefficient $`3/10`$ on a Kepler ellipse with periapsis 1 and period $`P=2\pi(1-e)^{-3/2}`$, let $`M(e)`$ be the supremum of the spin at all later apoapses over all launches from rest at periapsis. Then

```math
\lim_{e\uparrow1}\frac{M(e)}{\log P}=\frac{3}{4\sqrt2}.
```

The limit holds along all $`e\uparrow1`$. The proof is in `proof.md`. It is computer assisted: the positive kick at every spin is checked with outward rounded arithmetic. It has had one review inside this project and no outside review.

## Claims

1. The limit above. The upper half uses an invariant curve just above $`\frac{3}{4\sqrt2}\log P`$. The lower half pushes a whole circle of phases upward, one encounter after another.
2. Kick law. For large spin $`\omega\le\frac{5}{4b}\log P`$, with $`b=\frac{4\sqrt2}3`$, one full nonlinear encounter changes the spin by $`-c_*\omega^{3/2}e^{-b\omega}(\sin2\varphi+o(1))`$ with $`c_*=4.769\ldots`$
3. For the parabola and every incoming spin $`\omega\ge8`$ some orbit gains spin (explicit constants).
4. The same for every incoming spin in $`[0.181,8.0099]`$ (interval arithmetic).
5. A parabolic launch from rest at periapsis leaves with spin at least $`0.2175`$.

Claims 1 and 2 are proved in `proof.md`. The program does not prove them. Its line `CLAIM 1: PASS` means that the finite inputs of the limit theorem hold (Claims 3 to 5, the overlap of the spin ranges and the constant). Its line `CLAIM 2: PASS` means that a consistency check at four spins agrees with the kick law.

## How to reproduce

`python3 -I verify.py` from inside this folder. It needs numpy and mpmath, takes about 80 seconds on one core, and exits 0 only if all claims pass. An optional argument gives the number of processes. The saved output is `check_output.txt`.

- Claims 3, 4 and 5 are checked with enclosures rounded outward: midpoint-radius arithmetic for the orbits and the upper sums, interval arithmetic for the scalar inequalities, and exact fractions for decimal constants. A floating point search only proposes parameters. The enclosure functions are tested against mpmath with 50 digits.
- There are two negative controls. A wrong contour and a mirrored orientation must both be rejected.
- The consistency check for Claim 2 compares the kick with its first-order value at the incoming spin. The ratio is enclosed in $`[0.996,0.999]`$ and $`[0.997,1.003]`$ at periapsis spins 5 and 6, and only in $`[0.988,1.007]`$ and $`[0.975,1.047]`$ at 7 and 8, where the enclosures are wide. The tolerances (0.5 percent at 5 and 6, 5 percent at 7 and 8) were set after the enclosures had been seen. No proof step uses this check.

The programs in `src/` are floating point tests and are not part of the proof. Their outputs are in `runs/`.

- `ellipse_arc.py`: one step of the climb on true ellipses.
- `random_launches.py`: random launches from rest over up to 3000 revolutions. The spin climbs as expected, but slowly. For $`e\ge0.99`$ these runs stop below $`\frac{3}{4\sqrt2}\log P`$, so they illustrate the climb and do not confirm the limit.
- `hj_line.py`: the bounds behind Claim 3.
- `orbit_scan.py`: parabolic kicks with a different integrator.
- `geometry_and_derivatives.py`: the estimates of Lemmas 3.1 and 3.2 and of Proposition 5.3.

## What was known and what is new

The closest earlier result is the note of the proposer (https://github.com/DelicateNorman/kepler-spin-ceiling). It proves the upper half. It also proves that spin above $`4.04/\sqrt2`$ is reached at the fifteenth apoapsis for $`0.999\le e\lt 1`$, and it leaves the divergence of $`M(e)`$ open. New here are the lower half and so the limit, the kick law for the full nonlinear equation, and the positive kick at every incoming spin from $`0.181`$ on. The comparison of two generating functions in complex time follows a known method (arXiv:1207.6531, Theorem 3.2). The upper half is proved again here, independently of the note.

## What stays open

- How many encounters the climb needs. Only finiteness is proved.
- An explicit $`e`$ from which $`M(e)`$ is within a given distance of the limit.
- The next term. The kick law suggests $`\frac1b\cdot\frac32\log\log P`$, which is a heuristic here.
- Other torque coefficients. The upper half and the kick law hold for every fixed positive coefficient. Claims 3 to 5 were checked only for $`3/10`$.

## Status of the problem and changes

- When this was written the problem was a pending proposal without a permanent number (issue 10664). Its thread held only the automatic intake message.
- The first version of `proof.md` used a second derivative of the parabolic kick in Lemma 10.2 without a proof that it exists. The present version uses only the first derivative, and Lemma 10.0 proves that it is continuous. The claims did not change. `log.md` lists all changes.
