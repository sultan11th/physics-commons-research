# Exact return in every elliptic Bean film

**Answer: yes.** For every $`a\gt 1`$, $`H\gt 0`$ and $`0\lt q\le H`$ the field path $`0,H,H-q,H`$ gives $`u(3)=u(1)`$. The entire sheet current returns after one partial field reversal.

The key new step is a monotonicity theorem. Let $`d`$ be the distance to the complement of the ellipse $`x^2/a^2+y^2\lt 1`$. Then $`F=(-\Delta)^{1/2}d`$ does not increase in $`|x|`$ or in $`|y|`$ inside every ellipse (Theorem 1 of `proof.md`). It gives the order of the gaps $`d-U_s`$ and of the increments $`U_b-U_c`$, and with it the return (Theorem 2).

## Method in short

The components of the inner normal field $`-\nabla d`$ are extended to three dimensions in two ways. One is the harmonic extension. The other is the rotation about the long axis. The rotated field is superharmonic (after an explicit correction for long ellipses), so it lies above the harmonic one. The normal derivative at $`z=0`$ then has the sign that is needed. For $`a^2\ge1.94`$ this needs one bound on a half spheroid, which is proved by interval arithmetic and two hand lemmas.

## Claims

The two theorems rest on the written proof in `proof.md`, which uses Claims 1 to 4. Claims 5 and 6 are independent floating point evidence and are not part of the proof.

1. **Exact algebra, $`y`$ direction.** The comparison function $`S_y`$ satisfies $`\Delta S_y=\partial_y(\mu+1/r)`$, and $`\mu`$ and $`1/r`$ decrease in $`y`$, for every $`a\gt 1`$.
2. **Exact algebra, $`x`$ direction.** $`S=\cos\psi`$ is superharmonic for $`a^2\le1.94`$, and $`Sf`$ is superharmonic in the half spheroid for every $`a\gt 1`$ (rational Bernstein coefficients).
3. **Interval arithmetic.** For $`a^2\ge1.94`$ the harmonic extension $`P`$ satisfies $`P\le\cos\psi(1-\frac15\sin^2\omega)`$ on the spheroid, outside the two zones of Claim 4. The certified quotient of bound and target is below 0.999 (the run gives values below 0.995).
4. **Numbers of the two hand lemmas.** In the zone $`\cos\psi\ge0.79`$ the two sides compare as $`0.7101\lt 0.7306`$. In the corner zone $`B,\nu\le0.0051`$ the bound is below $`0.747`$, and $`0.8`$ is needed. This zone overlaps the boxes of Claim 3, which start at $`0.005`$.
5. **Evidence.** Sampled values of $`F`$ do not increase in $`|x|`$ and $`|y|`$, and sampled harmonic extensions stay below the comparison functions.
6. **Evidence.** On lattices for $`a=1.3,2,3`$ the gaps are ordered and $`d-2(U_b-U_c)`$ and $`U_H-2(U_b-U_c)`$ have axis slopes at most 1.

## Reproduce

`python3 -I verify.py` (Python 3.12.9, numpy 2.3.4, sympy 1.14.0, mpmath 1.4.1). It takes about 90 seconds on one core and exits 0 only if all claims pass. `python3 -I verify.py 3` runs one claim. The saved output is `check_output.txt`. Negative controls: a correction that is too small, no correction, a demanded bound below the true value, and a load that grows with $`|x|`$. Each must fail, and does.

## Assumptions of the computation

The interval part assumes IEEE double arithmetic and that the library functions arctan, arsinh, sin and cos are accurate to $`10^{-13}`$. The program tests this on random and extreme arguments against 50 digit values. It tests the interval operations and the enclosures of the cell masses in the same way, without tolerance.

## Closest earlier result and what is new

- Zhang and Cui, https://github.com/DelicateNorman/elliptic-film-memory (commit b0f13ec). They give the static obstacle problem, the criterion that $`d-2(U_b-U_c)`$ is 1-Lipschitz, and the reduction to an order property. They write that they have not established the required global order on ellipses. They also show failure on some other ovals.
- Brandt, https://arxiv.org/abs/cond-mat/9902187, Eq. (20), builds moment loops of films, ellipses included, from the virgin curve. This concerns the moment only and is stated without a proof for ellipses.
- Mikitik and Brandt, https://arxiv.org/abs/cond-mat/9902186, give an approximate critical state of the ellipse.

New here: the monotonicity of $`(-\Delta)^{1/2}d`$ on every ellipse, the exact order of gaps and increments that follows, and the return theorem for all $`a`$, $`H`$ and $`q`$. The reduction is written out again so that the proof is self-contained.

## Status of the question

The problem was posed in public issue #11247. That it is open rests on the statement of its proposers. On 2026-12-28 at 08:19 UTC their repository still had the single commit b0f13ec, and the public issue search listed no submission.

## What stays open

Nothing in the question as stated. Not covered: other shapes, field dependent critical currents, creep and nonuniform fields. A proof of Claim 3 without a computer is also open.
