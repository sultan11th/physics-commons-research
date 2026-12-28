# The teardrop-heart is a limit of locally minimizing figure-eight knots

**Result.** Miura's Conjecture 6.1 (arXiv 2610.32320, Section 6) is true. For every sufficiently small $`r`$, not only along a sequence, there is a local minimizer $`\gamma_r`$ of the bending energy $`B`$ among unit-speed $`H^2`$ curves of type $`4_1`$ with thickness at least $`r`$ such that, after a rigid motion, $`\|\gamma_r-\gamma^*\|_{H^2}\le Cr^{1/2}`$, where $`\gamma^*`$ is the normalized teardrop-heart. Local minimality is against all nearby admissible curves in space. No symmetry and no contact is imposed.

The energy is $`B(\gamma_r)=B(\gamma^*)+L^2J^*r+o(r)`$ with $`J^*=2\sqrt{f^2+4kfA}\in[5.108,5.112]`$ and $`L^2J^*\in[1393,1395]`$.

**Mechanism.** At the tangential double point the two strands must wind once around each other at distance $`2r`$. This forces a relative tilt of order $`r^{1/2}`$. By an exact identity the tilt is coupled to the two crossing gaps. For the figure-eight side the coupling makes opening a crossing cost energy at first order in the gap. This beats the known negative direction of the second variation.

## Claims

The theorem above is proved in `proof.md`. The program does not test it. Claims 1 to 4 are the numerical inputs of the proof and are certified in interval arithmetic by `verify.py`. Claim 5 is a set of tests.

1. Enclosures of the constants $`m,h,b,k,L`$, of the crossing $`P_R`$, of $`f\in[1.325365284325,1.325365284326]`$ and of $`\mathsf K=k/(2x_R)\in[0.977770,0.977772]`$. In particular $`f\gt 0`$ and $`\mathsf K\gt 0`$.
2. The vertical second variation with closed crossings and free slopes at the tangency is at least $`0.25\|\omega\|^2`$ off the rigid motions. The floating point value of the best constant is about $`0.273`$.
3. The in-plane form with the overlap correction is at least $`0.15\|\varphi\|^2`$ off the rotation and the parameter shift. The floating point value of the best constant is about $`0.160`$.
4. $`0.935\le A\le0.9368`$, so $`J^*\in[5.108,5.112]`$ and $`L^2J^*\in[1393,1395]`$. $`A`$ is the vertical energy of a unit tilt with closed crossings.
5. Floating point tests: the energy identity, the coupling identity, the local model bound, and explicit thick curves with determinant 5 whose energy excess approaches $`J^*\rho`$. The opposite tilt gives determinant 3 (trefoil). These tests are not part of the proof.

## Reproduce

`cd out`, then `python3 -I verify.py` (numpy and mpmath, about 20 seconds on one core, exit code 0 only if all claims pass). The saved output is `check_output.txt`. Negative controls are included: removing the crossing condition, removing the closure condition, a too large constant, and the opposite tilt.

Optional: `python3 -I src/rod.py 1e-3 0.01 1` minimizes a full discrete thick rod from a random start. `python3 -I src/fe_check.py 200` is a finite element check of the quadratic forms. Logs are in `runs/`. In nine rod runs at four radii the energy excess over $`\rho`$ lies above $`J^*`$ by $`10.8\rho^{1/2}`$ to $`13.5\rho^{1/2}`$, and the contact forces at the crossings agree with the prediction. The excess is measured from the discrete planar critical point. Measured from the sampled target it is not reliable at $`\rho=10^{-4}`$ and can fall below the certified range of $`J^*`$ (see Section 8 of `proof.md`).

## Closest earlier results and what is new

- Miura (arXiv 2610.32320) states the conjecture and proves that the global minimizers do not converge to a planar curve. There is no local result there.
- Zhang and Cui (the analysis published with the problem) prove that contact pairs near all three double points are necessary, and find a negative direction for slopes that are fixed at the tangency. They state that existence and stability remain open.
- Reiter and von der Mosel (arXiv 2610.26823, Section 13) and Clauvelin, Audoly and Neukirch (arXiv 0812.2881, Section 7.7.1) have the local model of two strands with a disk obstacle and a winding condition. The matching to the outer knot is not established there.
- New: the coupling identity and its sign, both coercivity bounds with free slopes, the coefficient of order $`r`$, and the proof that the local minimizers exist.

## What is used and what stays open

Hypotheses taken from outside:

- Uniqueness of $`m`$ and $`h`$, as given in the problem statement. The program proves only that they exist in the printed intervals.
- Miura's Proposition 3.2 (arXiv 2610.32320, a preprint): the target has exactly three double points, and the crossings are transverse. This includes the uniqueness of $`P_R`$. The program proves only existence in the printed intervals.
- The table of knots with at most four crossings and the isotopy extension theorem.

Open: explicit values of $`r_0`$ and $`C`$, uniqueness of the local minimizer near the teardrop-heart, the exact contact set, and the analogous questions for the cage and catapult shapes.
