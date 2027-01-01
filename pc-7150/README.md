# No: smooth contact forms under (H2) need not have an elliptic orbit in the fibre class

**Question (PC-7150).** Let $`\alpha`$ be a $`C^\infty`$ contact form on a Boothby-Wang manifold that satisfies (H1) or (H2) and the index hypothesis of Abreu and Macarini. Must $`\alpha`$ have an elliptic closed orbit in the fibre class $`a`$ without a symmetry assumption?

**Answer.** No. There are smooth counterexamples under (H2) in every dimension $`2n+1\ge3`$. So the non-trivial symmetry group in Theorem A of arXiv:1411.2543 cannot be dropped in case (H2). Section 2.3 of that paper says: "The hypothesis of non-triviality of G in Theorem A is probably just technical, but it is crucial in our argument." In case (H2) it is not just technical.

**Case (H1) is not decided here.** It contains the questions on smooth dynamically convex hypersurfaces and pinched Finsler spheres. The passage in arXiv:2106.10245, Section 1.1, that the problem entry gives for the open status is about spheres, so it belongs to case (H1). The sentence that matches the result here is the one quoted above from arXiv:1411.2543. The counterexample settles the question as it is stated, for a form under "either (H1) or (H2)".

## Claims

1. Exact formulas for the Reeb field of $`\beta/K`$ in a tube around a fibre, and the multipliers $`-e^{\pm c}`$ of the doubled fibre. (Proof: Lemmas 2 and 6. Check: exact, symbolic, $`n=1,2,3`$.)
2. Tube lemma. With parameters that satisfy the explicit inequalities (S1) to (S3), the centre is the only closed orbit in the tube that winds once. Per fibre turn each elliptic plane turns by an angle between $`\varepsilon/5`$ and 3.4 in absolute value, which is less than $`2\pi`$. (Proof: Lemma 5. Check: rational arithmetic for $`n\le8`$, numerical orbits.)
3. The centre has index in $`[-n,n]`$ relative to the fibre, and it is hyperbolic. (Proof: Lemma 6. Check: numerical, 19 sign patterns, $`n\le3`$.)
4. Theorem 1. If (H2) holds, $`c_1(TN)=\lambda\omega`$, and $`\omega`$ has a bounded primitive on the universal cover, then $`\xi`$ is supported by a smooth form with finitely many closed orbits in class $`a`$, all non-degenerate and hyperbolic, with index at most $`\mu_{RS}(\varphi)+n`$. This applies to $`N=\Sigma^n`$ for every $`n\ge1`$, where $`\Sigma`$ is a closed surface of genus at least 2. (Proof: proof.md, Section 4. The check covers only finite ingredients.)
5. Theorem 2. For linear symplectic tori $`T^{2n}`$ there is such a form whose closed orbits in class $`a`$ are all non-degenerate and not elliptic. With Theorem 1 this covers every base with (H2) when $`n=1`$, and there all these orbits are hyperbolic. (Proof: proof.md, Section 5. The check is a simulation over $`T^2`$.)

## Idea

Under (H2) the class $`a`$ is central of infinite order, so only closed orbits that wind once count. Take $`K=1+\varepsilon H`$ with a Morse function $`H`$. Near its critical points raise the rotation in the elliptic planes to a half turn per fibre and add a small resonant term. The multipliers become $`-e^{\pm c}`$. New elliptic orbits can only appear in multiples of $`a`$. Long orbits in class $`a`$ are excluded by an area estimate.

## What was known

- Abreu and Macarini, arXiv:1411.2543, Theorem A (elliptic orbit under a symmetry) and Theorem B (an index bound on an iterate instead).
- The closest earlier results for the local step: Colin, Ghiggini and Honda, arXiv:1208.1074, Lemma 2.5.4, and Bao and Honda, arXiv:1412.0276, Theorem 2.0.2 (dimension 3, all orbits below an action bound are made hyperbolic by a smooth change). The case $`n=1`$ here is close to a corollary of the second result together with the estimate that orbits in class $`a`$ are short. It is not the main novelty.
- Shibata, arXiv:2612.21436, and Wang, arXiv:2612.27827: $`C^2`$ forms on spheres with all closed orbits hyperbolic, with smooth doublings as a first step. Remark 1.1 of the second paper announces a $`C^2`$ version on all prequantization bundles, from a companion manuscript ("Hyperbolic closed Reeb orbits on prequantization bundles") that we did not find in repeated searches. The announcement has no statement for $`C^\infty`$ forms and none on the index.

New here: a $`C^\infty`$ answer to the question in all dimensions, with the index hypothesis, the area estimate that removes long orbits in class $`a`$, and the tube lemma with explicit inequalities for small boundary rotation and with saddle planes.

## What stays open

- Case (H1).
- Bases with (H2) and $`n\ge2`$ that are neither linear tori nor have a bounded primitive. Other examples are not needed for the answer.
- For tori with $`n\ge2`$ we prove "not elliptic" and not "hyperbolic".

## Reproduce

`python3 -I verify.py` (numpy and sympy, about 20 seconds). The output is in `check_output.txt`. Claims 4 and 5 are not machine-verified theorems. Their PASS means only that the listed finite or numerical checks pass. The theorems rest on `proof.md`. Theorem 1 does not use that $`\pi_1(N)`$ is torsion-free. `src/lemma5_random.py` is a second test of the tube lemma at the limits of the parameters, with its output in `runs/`.
