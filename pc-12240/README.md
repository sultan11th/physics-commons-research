# PC-12240: H^2 patches touching a wall, generalized SQG, 1/6 < alpha <= 1/4

**Answer.** The H^2 patch problem on the half-plane is locally well-posed for no alpha in (1/6, 1/4]. Yes, wall contact can destroy H^2 regularity at once.

**Already stated, without proof.** Jeon and Zlatoš (arXiv:2509.01687, Section 1) write: "If we take $`\alpha\gt \frac{1}{6}`$ and $`\beta\in(\frac{3}{2},\frac{1}{1-2\alpha})`$ (so that the patch boundary can be $`H^{2}`$), the patch would have to experience instantaneous loss of $`H^{2}`$ regularity because $`{\beta(1-2\alpha)}\lt 1`$."
Their reason is the velocity profile of the datum at the initial time. They give no theorem and no proof, and say nothing about solutions at positive times. The proof is what is new here.

**Theorem 1.** Let 1/6 < alpha <= 1/4 and 3/2 < b < 1/(1-2alpha). Take one patch whose boundary touches the wall only at the origin, equals x2 = |x1|^b near it and is smooth elsewhere.
This boundary is in H^2. For no T > 0 is there a patch solution on [0,T] with this datum and bounded H^2 norm of the boundary.

The solution notion is weak (weak form of the transport equation, curves continuous in time, bounded H^2 norm). It contains the definitions used in the literature (Section 7 of `proof.md`, with proofs: Fréchet or Hausdorff continuity of the curves, and contour equations with tangential terms).

## Claims

1. Theorem 1. Proved in `proof.md`. The program checks only the exponent conditions, exactly.
2. Evolution law. The height h of the boundary over the wall satisfies h_t = -dF/dx, where F is the integral of u1 from the wall to the boundary (Lemmas 1 and 2). Proved. The formulas and signs are tested against area integrals.
3. Lag of the interface. If h(q) = 0 then u1(q,0) - u1(x,y) >= c h(x)^(1-2alpha) - L|x-q| for 0 <= y <= h(x), with c > 0 depending only on alpha (Lemma 5). Proved. Tested with explicit constants on random profiles.
4. Contact persists and can be followed. On the boundary |u2| <= C1(|h_x| h^(1-2alpha) + h) (Lemma 3, proved and tested). Hence there is a C^1 path q(t) with h(q(t),t) = 0 and q' = u1(q,0,t) (Lemma 4, proved, not tested by the program).
5. Comparison. The area a(r,t) under the boundary between q(t) and q(t)+r satisfies a_t >= c (a_r)^(2-2alpha) - L r a_r. This contradicts a(0,t) = 0 for the datum of Theorem 1 (Section 6). Proved. The closed form and sample contradictions are checked at 50 digits.
6. General theorem. For 0 < alpha < 1/2 and 2alpha <= gamma <= 1 no solution with bounded C^{1,gamma} norm exists if the area under the initial boundary on the upstream side of a contact is not O(r^(1+1/(1-2alpha))). For 1/6 < alpha <= 1/4 such data are dense, in H^2, among all H^2 data with wall contact (Theorem 2, Corollary 3). Proved. The program checks the exponents exactly.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 20 seconds). Output in `check_output.txt`. Claims 2 to 4 are floating point tests of proved statements. They are not part of the proof.

## Closest earlier result

Jeon and Zlatoš, arXiv:2509.01687, Section 1, state this answer in a paragraph on sharpness, with the same datum and the velocity profile C - c x2^(1-2alpha) at the initial time. They give no theorem and no proof.
New here is a complete proof of nonexistence: persistence and tracking of the contact, a lag estimate that holds for every admissible profile at positive times, and the contradiction on every time interval.
Jeong, Kim and Yao (arXiv:2305.04300, Theorem B) and Zlatoš (arXiv:2305.02427, Theorem 1.2) prove ill-posedness from the same shear for solutions that are not patches.

## What stays open

- An evolution whose H^2 norm is finite at each positive time but unbounded as t tends to 0 is not excluded. It is not an H^2 solution in any of the definitions above.
- No rate is given. The theorem says that the supremum of the H^2 norm over [0,T] is infinite for every T > 0, but gives no lower bound for the norm as a function of time.
- The evolution after the loss of H^2 regularity is not described.
