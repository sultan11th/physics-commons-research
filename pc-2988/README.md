# No: the product formula for quantum Steenrod powers fails beyond the monotone case

**Answer: no, for every prime p.** Let $`X_1=\mathbb P(\mathcal O\oplus\mathcal O(-1)^{\oplus(p+3)})`$ over $`\mathbb{CP}^p`$ and $`X_2=\mathbb{CP}^p`$, with toric Kähler forms of rationally independent periods. Let $`h`$ and $`g`$ be the hyperplane classes of the two projective spaces. Then

```math
\kappa(QSt_p(a_1)\otimes QSt_p(a_2))=(-1)^{|a_1||a_2|p(p-1)/2}QSt_p(\kappa(a_1\otimes a_2))
```

is false for $`a_1=h`$, $`a_2=g`$. Here $`QSt_p`$ is the operation of Bai and Xu (arXiv:2606.15847, Theorem H).

Let $`B`$ be a line in the zero section of $`X_1`$ (so $`c_1(B)=-2`$) and $`L`$ a line in $`X_2`$. In the coefficient of $`q^{2B+L}`$ the left side is zero in all orders of $`t`$ and $`\theta`$. On the right side the part at $`t=\theta=0`$, paired with $`h^p\times g^p`$, is $`-1`$.

The smallest case is $`p=2`$, where $`X_1`$ is a $`\mathbb{CP}^5`$-bundle over $`\mathbb{CP}^2`$ and $`X_2=\mathbb{CP}^2`$.

## Reason

The operation counts only curves without symmetry, by FOP transverse perturbations. Curves with $`\mathbb Z/2`$ symmetry carry a part of the rational count. The integer count is the rational count minus this part. For the product manifold the rational count is 0 and the part with symmetry is $`\tfrac12+\tfrac12=1`$.

## Claims

1. The coefficient of $`q^{2B+L}`$ on the product side is zero. Proved (proof.md, Lemma 1). The program checks only the degree arithmetic, for $`2\le p\lt 200`$.
2. Count formula: for a normally complex derived orbifold with isotropy of order at most two and $`\rho\ge0`$, the isotropy-free count equals the rational Euler number minus $`\int_F c_\rho(E_--N_-)`$ over the $`\mathbb Z/2`$ locus $`F`$. Proved (Lemma 2). The program tests it on $`\mathbb{CP}^2/(z\mapsto-z)`$ in 40 cases by exact solution counts.
3. The count in class $`2B+L`$ with inputs $`h\times g`$ ($`p`$ times) and output constraint $`h^p\times g^p`$ is $`0-(\tfrac12+\tfrac12)=-1`$ for every $`p\ge2`$. Proved (Lemmas 3 to 11). The program recomputes the fixed locus terms by torus localization for $`p=2,3,5`$ and the rational number 0 for $`p=2`$.
4. Test, not a proof: rational number minus fixed locus terms is an integer in all 104 tested cases for other bundles.
5. So the identity fails mod $`p`$ for every prime $`p`$. Proved (Section 6). The program only checks that $`-1`$ is nonzero mod $`p`$ for $`p\lt 1000`$, which is trivial arithmetic. The evidence from the program is in claims 2 to 4.

## How to reproduce

`python3 -I verify.py` from this folder. It needs sympy, takes about 3 minutes on one core, and exits with code 0 only if all claims pass. `python3 -I verify.py -j8` uses 8 processes for claim 4. Claim numbers can be given as arguments. The output is in `check_output.txt`. Negative controls are in claims 2 and 4.

## Hypotheses and what stays open

- The result is about the operation as defined by Bai and Xu. The operation is defined in arXiv:2606.15847, a preprint of 2026 that we treat as not refereed. Its construction, its normal complex structure (Proposition 16.6 there) and its independence of choices (Theorem N, Theorem 24.2, Proposition 24.4 there) are used as stated and were not proved again here. The question is posed for this operation, so the answer depends on this definition. The complex structure is the integrable toric one.
- The program does not test Lemmas 6 and 7 of proof.md, which connect the chart of Bai and Xu with the algebraic count. They rest on the written proof.
- $`X_1`$ is not semipositive. Whether the identity holds when the factors and the product are semipositive but not monotone is not decided here.
- A corrected product formula is not given.

## Closest earlier results

- Bai, Shelukhin, Wilkins, Xu, arXiv:2607.25960, Theorem 1.11: the identity holds when $`X_1`$, $`X_2`$ and $`X_1\times X_2`$ are monotone. Remark 1.12 leaves the general case open: "We expect that proving Theorem 1.11 in general is a subtle problem." New here: the general identity is false.
- Bai, Xu, arXiv:2201.02688, Remark 1.9: other axioms (symmetry in the marks, forgetting marks, splitting) may fail for FOP counts. The product property is not mentioned there.
- Hirschi, Swaminathan, arXiv:2212.11797, Theorem 1.3: rational Gromov-Witten invariants satisfy a product formula on all closed symplectic manifolds. So the failure is special to the integer count.

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `result.json`.
