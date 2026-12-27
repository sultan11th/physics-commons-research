# The excess charge of Engel-Dreizler atoms grows linearly in Z

**Question.** In the exchange-free Engel-Dreizler model at fixed $`\alpha,\lambda`$ with $`\alpha\lambda\le1/1233`$, is the excess charge of minimizers bounded by $`C(\alpha,\lambda)K`$ when $`\alpha^3Z_k^2\gt 1/137`$ is allowed?

**Answer: no.** Already for one nucleus, $`\liminf_{Z\to\infty}N_Z/Z\ge\nu`$ with a universal constant $`1\lt \nu\lt 2`$. So $`N_Z-Z`$ grows at least like $`(\nu-1)Z`$. With the known bound $`N\lt 2.56Z`$ this is the exact order.

**Mechanism.** The gradient coefficient grows only like $`\log p`$. For large $`Z`$ the electrons collapse to an exponentially small core. The core is governed by a scale-invariant quotient $`C[u]/\int|\nabla u|^2`$. Every maximizer of this quotient holds strictly more than one electron per unit nuclear charge.

## Claims

1. (Proved) If $`\alpha_n\lambda_n`$ is bounded and $`\alpha_n^3Z_n^2\to\infty`$, then every sequence of atomic minimizers (free, or with $`N\le M`$, $`M\ge2Z`$) has $`\liminf N_n/Z_n\ge\nu\gt 1`$. At fixed $`\alpha,\lambda`$ the excess charge is unbounded in $`Z`$.
2. (Proved, constants certified) The quotient has a maximizer and its supremum satisfies $`0.0386\le I\le0.0462`$.
3. (Proved) Every maximizer, radial or not, has electron number strictly between 1 and 2 per unit nuclear charge.
4. (Proved) $`\log(-E_Z)=(\frac{4\pi^2\alpha I}{3\lambda}+o(1))Z^{4/3}`$ at fixed $`\alpha,\lambda`$.
5. (Numerical) The radial solution of the core problem has $`I\approx0.040038`$ and electron number about $`1.4523`$.
6. (Numerical) At $`\alpha=1/137`$, $`\lambda=1/9`$ radial critical points have excess about 0.012 at $`Z=2000`$, about 64 at 3000, about 2073 at 10000 and about 17992 at 50000. It is not certified that they are minimizers.

## Reproduce

`python3 -I verify.py` from inside this folder (numpy, scipy, mpmath, about 5 seconds). The output is in `check_output.txt`. The full proof is in `proof.md`. The checker tests the ingredients of claims 1, 3 and 4. It does not replace the proof. The atom profiles in `runs/` were made with `python3 src/run_atoms.py 3000 runs`. The checker solves the same equations with a second discretization (fourth-order collocation). It starts from the saved profiles, twice also from a profile perturbed by about 20 percent in the core. So claim 6 is a confirmation of the saved solutions, not an independent search for them. Claim 5 is solved from an analytic starting guess.

Claim 4 is a theorem. The numbers printed for it come from the uncertified critical points of claim 6, so they are only a weak illustration. For them the energy is computed in two ways, by direct summation and by the dilation identity, and $`\log(-E/(\alpha Z^{5/3}))/\Lambda`$ rises from 0.31 at $`Z=3000`$ to 0.46 at $`Z=50000`$, toward the limit $`1/2`$.

## Closest earlier results

- Benguria and Siedentop, arXiv:2611.14497, Theorem 2.1: $`Q\lt 5.913\lambda^{3/2}K`$ if $`\alpha\lambda\le1/1233`$ and $`\alpha^3Z_k^2\le1/137`$. They write: "The large-coupling regime at fixed $`\alpha`$ is outside the present theorem and is left to a separate study." The result here shows that the second hypothesis cannot be dropped.
- Chen and Siedentop, arXiv:1912.00205: existence of minimizers and $`N\lt 2.56Z`$. This is an upper bound. The lower bound of order $`Z`$ is new. After their Theorem 3 they write: "one might conjecture also here that the maximal excess charge $`Q`$ is – like in the nonrelativistic case – bounded by one". The result here disproves this for large $`Z`$ at fixed $`\alpha,\lambda`$.
- Benguria, Brezis and Lieb, Commun. Math. Phys. 79 (1981), Lemma 13: mass larger than $`Z`$ for the radial nonrelativistic atom. Averaging the logarithm over spheres is a known device and is not claimed as new. To our memory it is in Lieb's 1981 review (Rev. Mod. Phys. 53, 603), which we could not open. New are the control of the cross term on spheres and the Riccati comparison.
- Benguria and Lieb proved a linear excess for bosonic atoms through a limit model (reported in arXiv:2206.15393, Theorem 8). The strategy is similar. The model, the quotient and the proof that its maximizers have mass above 1 are new.

## What stays open

The exact value of $`\nu`$, radial symmetry and uniqueness of the maximizers, convergence of $`N_Z/Z`$, the optimal threshold in $`\alpha^3Z^2`$, and the size of the excess for two or more nuclei.
