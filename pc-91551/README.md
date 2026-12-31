# Yes: the closest frequency pairs protect sqrt(N) excitations optimally

**Answer.** For $`k=\lfloor\sqrt N\rfloor`$, $`N^{3/2}\Gamma_{N,k}\to1/24`$ in probability. The statement is true.

**Stronger theorem.** Let $`A_{N,k}=\frac N8\sum_{a\le k}d_{(a)}^2`$, with $`d_{(a)}`$ the sorted internal gaps. For every fixed $`\kappa\lt 4/7`$ and every sequence $`1\le k\le N^\kappa`$, $`\Gamma_{N,k}/A_{N,k}\to1`$ in probability. The limit in the question is the case $`k=\lfloor\sqrt N\rfloor`$.

The proof has no unproved assumption and no numerical step. It is in `proof.md`.

## Idea of the lower bound

Take any eigenvector $`\psi`$ of width $`\Gamma`$ and put $`b=S^-\psi`$, so $`\|b\|^2=N\Gamma`$. The commuting charges $`R_j`$ of the model satisfy $`[S^-,R_j]=\sigma_j^-`$. So $`\sigma_j^-\psi=(r_j-R_j)b`$ is small when $`b`$ is small, except inside groups of very close sites. This forces almost all $`k`$ excitations into singlets on close pairs. For each such pair a balance identity gives $`|\langle\chi_a,b\rangle|\ge(1-o(1))Nd_a/(2\sqrt2)`$, where $`\chi_a`$ is $`\psi`$ with the singlet removed. The vectors $`\chi_a`$ are almost orthogonal. Bessel's inequality then gives $`N\Gamma\ge(1-o(1))\frac{N^2}8\sum_ad_a^2`$, with the sharp constant.

## Claims

1. For $`k=\lfloor\sqrt N\rfloor`$, $`N^{3/2}\Gamma_{N,k}\to1/24`$ in probability. Proved in `proof.md`. The program tests only the constant and the exponents.
2. For every fixed $`\kappa\lt 4/7`$ and $`1\le k\le N^\kappa`$, $`\Gamma_{N,k}/A_{N,k}\to1`$ in probability. The upper half holds for every fixed $`\kappa\lt 1`$. Proved in `proof.md`. The program tests the exponents of the lower bound exactly.
3. The charges commute with each other and with $`H`$, and $`[S^-,R_j]=\sigma_j^-`$. Proved in `proof.md` (Lemma 2), checked in exact arithmetic at $`N=5`$.
4. The two-point identity and the singlet identity (Lemmas 3 and 4). Proved, and checked in exact arithmetic at $`N=5`$.
5. The Richardson construction for the upper bound (Lemma 10). Proved, and checked in exact arithmetic for $`k=1,2,3`$ at $`N=5`$. Floating-point solutions at $`N=10^4`$ and $`10^5`$ with $`k=\lfloor\sqrt N\rfloor`$ follow the pair formula.
6. The finite inequalities of the lower bound (Lemmas 5 to 8) hold with the constants as stated on all 936 eigenvectors tested. The program prints the smallest slack of each lemma, with no tolerance added. All are positive. It also tests the slightly sharper constants that appear inside the proofs. This is a floating-point test. The proof is in `proof.md`.

## Reproduce

`python3 -I verify.py` (about ten seconds, one core, needs numpy). The output is in `check_output.txt`. Each claim line says what was tested. Negative controls: a flipped sign in one charge, a wrong factor in the singlet identity, exponents beyond $`4/7`$, and the constant $`N/4`$ in place of $`N/8`$.

`src/small_sizes.py N k samples seed` diagonalizes $`H`$ directly. Results are in `runs/small_sizes.txt`. The median of $`\Gamma/A`$ lies between 0.90 and 1.01 for the sizes tried ($`N`$ from 18 to 45 for $`k=2,3`$, and $`N=300`$, $`1200`$ for $`k=1`$). Single samples range from 0.81 to 5.80 at $`k=2,3`$. These sizes are far from the limit and are no evidence for a rate.

The theorem is a statement in probability, not for every sample. A ratio below one at small $`N`$ does not contradict it. In the other direction, a sample with three very close frequencies can have $`\Gamma`$ far above $`A`$, because two gaps that share a site cannot both hold a singlet. `src/triple_example.py` shows one with $`\Gamma/A`$ above $`7\cdot10^5`$ at $`N=8`$, $`k=2`$ (`runs/triple_example.txt`). Such triples are too few to matter in the limit.

The constants in the proof are asymptotic. For example, one row-sum bound with the stated constant needs $`N`$ of order $`10^{17}`$.

## Closest earlier result

The proposers' [partial proof](https://github.com/DelicateNorman/random-detunings-collective-loss/blob/d17930ef4fe805e09eec9d136c3fa1fa7bf91ab4/proof.md) has the upper bound for $`k\le\sqrt N`$ and the two-sided result for $`k\le N^{1/7}/\log N`$. It leaves the lower bound at $`\sqrt N`$ open. Section 5 of `proof.md` follows their upper bound. The lower bound, its method and the range up to $`N^\kappa`$ with $`\kappa\lt 4/7`$ are new. That close pairs in singlets decay slowly is a familiar picture. The charges are the standard ones of Richardson-Gaudin models.

## What stays open

Nothing in the question. Beyond it, the lower bound for $`k\ge N^{4/7}`$ and the true rate of convergence are not treated.
