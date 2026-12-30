# Convex four-body central configurations for power laws

**Question.** Four positive masses attract each other with the pair energy $`-m_im_j/r^a`$. Is there, for every $`0\lt a\le2`$ and all masses, exactly one strictly convex central configuration with the bodies 1,2,3,4 in counterclockwise order, up to rotation?

**Answer: yes.** It is unique for a much longer range of exponents, and we determine where uniqueness ends to within 0.0001.

- **Theorem A.** For every $`0\lt a\le18.7679`$ and all positive masses there is exactly one such solution up to rotation. It is a nondegenerate minimum and depends analytically on the masses and on $`a`$. The same holds for $`a=0`$, the logarithmic case of four positive point vortices.
- **Theorem B.** For the masses $`(7922,7922,1,1)`$ and every real $`a\ge18.768`$ there are at least three solutions.

The proof is computer-assisted. The full argument is in `proof.md`.

## Claims

1. For every $`0\le a\le2`$ and every strictly convex shape that satisfies Dziobek's relations, the $`2\times2`$ matrix $`G`$ of the shape has $`\lambda_{\max}(G)\lt 1`$. Checked by an interval branch and bound in `verify.py` (1288511 boxes, outward rounding).
2. For every $`0\lt a\le2`$ and all positive masses there is exactly one solution. The step from claim 1 to this statement is a written proof (`proof.md`, sections 1 to 3 and 7), not a computation. The program proves the polynomial identities of that proof symbolically and tests 40 random cases in floating point.
3. Claims 1 and 2 hold up to $`a=18.7679`$. The bound for $`2\le a\le18.7679`$ is checked by the program (3894361 boxes). The step to uniqueness is the same written proof.
4. For the masses $`(7922,7922,1,1)`$ and every $`a\ge18.768`$ there are at least three solutions. The program checks the needed inequality at every trapezoid solution for $`18.768\le a\le36`$ and a closed condition at $`a=36`$ that covers all larger $`a`$. The rest is the written proof in section 8. The program also tests the deformation formula of Lemma 8 in 60 digits.
5. For $`a=30`$ and the masses $`(10,10,1,1)`$ three different solutions are certified by the Krawczyk method. Their diagonals are $`(1.494638,1.235938)`$, $`(1.235938,1.494638)`$ and $`(1.371453,1.371453)`$, each with an error below $`10^{-6}`$, in the scale $`\omega^2=a\sum m_i`$.

## How the proof works

The Hessian at a solution is positive if $`\lambda_{\max}(G)\lt 1`$. The matrix $`G`$ does not contain the masses, so this is a statement about a four-parameter family of shapes (three shape parameters and the exponent). The program covers the whole family by boxes and proves the bound on each. Then a covering argument over all masses and exponents reduces the count to four equal masses, where the square is the only solution by a theorem of Albouy, Fu and Sun. For large exponents the symmetric trapezoid stops being a minimum. A minimum always exists, so it is not symmetric, and its mirror image is another solution.

## Reproduce

`python3 -I verify.py` (run inside this folder) needs numpy, mpmath and sympy and takes about 100 seconds on one core. It prints one line for each claim and a negative control, and it exits with 0 only if all pass. The saved output is `check_output.txt`. The programs in `src/` are floating point probes and independent tests, and `runs/` has their output. The proof does not use them. Tests on sampled shapes are only tests. The bound itself is proved by the complete run of `verify.py` together with sections 5 and 6 of `proof.md`.

## Closest earlier results

- T. S. Tomar, arXiv:2609.35632, Theorem A: uniqueness for $`a=1`$. That paper introduced the matrix $`G`$ and the covering argument. Section 7.3(3) lists other exponents as not attempted and names the bound $`\lambda_{\max}(G)\lt 1`$ as the missing part. The Hessian identity, the matrix $`G`$ and the covering argument are Tomar's. New here: this bound for all $`0\le a\le18.7679`$ with a different proof, the theorem for all these exponents, the vortex case $`a=0`$ for all positive circulations, and the failure from $`18.768`$ on.
- A. Albouy, Y. Fu, S. Sun, arXiv:0706.1194, Theorem 1: symmetry of the configuration for equal opposite masses, for all these exponents. We use it for four equal masses.
- A. C. Fernandes, L. F. Mello, C. Vidal, Nonlinearity 33 (2020), 388: the abstract states that the isosceles trapezoid is the unique convex central configuration for two adjacent pairs of equal masses and every exponent $`\ge4/3`$, where Newton is 3. So their exponent is $`a+2`$. As worded this contradicts claims 4 and 5, which have exponents of at least 20.768 in that notation. The paper is not openly available. We read the abstract only and do not know whether the theorem has a further hypothesis.
- Public review comment on the proposal of this question (Physics Commons issue 13443, 2026-12-29): it reports two different solutions for the masses $`(1,1,3,3)`$ and $`a=40`$. So failure for large $`a`$ was noted there first. New here is a proof, for the masses $`(7922,7922,1,1)`$ and every exponent from $`18.768`$ on.
- For $`a=0`$ and two pairs of equal vortices the convex solutions were classified by Hampton, Roberts and Santoprete, arXiv:1208.4204. For $`a=1`$ and a closed domain of masses there is an earlier computer-assisted proof, arXiv:2303.00201.

## What stays open

- The window $`18.7679\lt a\lt 18.768`$. In floating point the threshold is near $`18.76796`$, at a mass ratio near 7922.3. This value is not proved.
- A proof without a computer, and the sharp constant in the Hessian bound for each exponent.
