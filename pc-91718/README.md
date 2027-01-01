# PC-91718: the diameter exponent of the thermal spanning tree in the middle regime

**Answer: Yes.** For every fixed $`0\lt \gamma\lt 1/3`$ and every deterministic $`\beta_n\gt 0`$ with $`\log\beta_n/\log n\to1+\gamma`$,
$`\log D_n/\log n\to(1-\gamma)/2`$ in probability under the joint law of the energies and the tree.
Equivalently $`n^{(1-\gamma)/2-\kappa}\le D_n\le n^{(1-\gamma)/2+\kappa}`$ with probability tending to one, for every $`\kappa\gt 0`$.

This proves the middle line of Conjecture 1.3 of Makowiec, Salvi and Sun (arXiv:2410.16830v4). They write: "In this intermediate regime, we make
the following conjecture on the diameter of the random spanning tree." It also settles the exponent in Problem 1 of Kúsz (arXiv:2410.18269v2).

## Claims

1. **Main theorem.** The statement above. Proved in `proof.md`, sections 1 to 5. The program checks only the arithmetic of the exponents.
2. **Reduction to the kernel.** The part of the tree that spans the giant component of edges with energy at most $`(1+\epsilon_0)/n`$ is, up to total
   variation $`n^{-6}`$, the same for the full tree and for a fresh tree on the slightly larger giant (Lemma 1.2). So $`D_n`$ is $`n^{\gamma+o(1)}`$ times
   the diameter of a weighted tree on the kernel. Proved. Lemma 1.2 is also checked exactly on small graphs.
3. **Few merges.** After strong and near-critical edges of the kernel are contracted or lowered, each component of the tree outside the percolation giant
   contains at most a constant number of giant vertices (Proposition 4.6). Proved. Its two exact ingredients (Lemmas 4.1 and 4.5) are also checked exactly on small graphs.
4. **Kernel percolation.** The percolation giant on the kernel expands up to a logarithm, and all clusters used in claim 3 have at most $`O((\log n)^3)`$ vertices
   (Proposition 3.1). Proved. The finite formulas are checked exactly, and the cluster sizes are only simulated.
5. **Square-root theorem with explicit losses.** If a weighted graph on $`m`$ vertices is balanced up to $`\Theta`$ and mixes in time $`\Theta`$, its spanning tree has diameter
   between $`\frac12\Theta^{-11}m^{1/2}`$ and $`4\Theta^4m^{1/2}`$ with probability at least $`1-100/\Theta`$ (Theorem 2.1). Proved. Its ingredients are checked on finite cases.

A line `CLAIM k: PASS` of the program refers only to the finite checks named in that line. The limit theorem rests on the written proof.

## How to reproduce

`python3 -I verify.py` inside this folder. Standard library only, well under a minute, output in `check_output.txt`. It contains negative controls.
`python3 -I src/sample_kernel.py N SEED bumped` (or `raw`) samples the kernel tree exactly for one random graph (needs numpy).
The 92 samples with $`N\le3000`$ in `runs/kernel_samples.txt` show at most 5 merged giant vertices per component, outer paths of at most 95 steps,
and a mean diameter between 3.3 and 3.9 times $`N^{1/2}`$.

`python3 -I src/cluster_sizes.py N SEED` repeats the cluster simulation of claim 4 with another seed. In `runs/cluster_sizes.txt` (8 seeds per size)
the median size of the largest cluster of the sets $`H_i`$ is 160, 268.5, 373.5 and 453.5 for $`N=16000`$, $`64000`$, $`256000`$ and $`1024000`$.

Limits of the simulations. All of them use $`g=1`$ and $`\delta=0.2`$, so $`\delta\lt g/4`$ holds as in section 3 of the proof. The other conditions of the proof
($`g\ge50`$, $`\delta\le(1-3\gamma)/250`$, a small level spacing and a small $`\eta`$) are not met. The simulations are illustrations. The proof does not use them.

Only the limit statement is claimed. The constants of the proof are large. With $`g=50`$ and $`\beta_n=n^{1+\gamma}`$ the parameter $`\epsilon_1=g\,n^{-\gamma}\log n`$
falls below $`1`$ only at about $`n=10^{80}`$ for $`\gamma=0.05`$, $`10^{37}`$ for $`\gamma=0.1`$, $`10^{17}`$ for $`\gamma=0.2`$ and $`10^{11}`$ for $`\gamma=0.3`$.

## Idea of the proof

- On the kernel (about $`n^{1-3\gamma}`$ vertices, almost all of degree 3) the conductances are $`n^{X_e}`$ with $`P(X_e\gt s)\to g/(g+s)`$, so they differ by powers of $`n`$. The level $`X=g`$ is critical for percolation.
- Take the giant $`W`$ of the edges with $`X_e\gt g-\delta`$. Inside $`W`$ resistances are at most $`n^{-(g-\delta)}`$ up to logarithms.
- Bump the edges above $`g+\delta`$ inside $`W`$, and also the edges outside $`W`$ above $`g-\delta-\eta`$. After this every outside edge is weaker than the connections inside $`W`$ by a factor $`n^{-\eta}`$.
- Orient the tree to a root in $`W`$. The chance that $`k`$ given giant vertices all leave through outside edges is at most $`n^{-\eta k/2}`$. This bounds the merges.
- A walk started outside $`W`$ climbs through finitely many percolation levels and meets only polylogarithmically many vertices before it enters $`W`$. This bounds the depth.
- What remains is a tree on a balanced, fast mixing graph, with losses $`n^{O(\delta)}`$. Then $`\delta\to0`$.

## What is known and what is new

- Closest earlier results: the thesis of Makowiec (arXiv:2507.07702) reduces $`D_n`$ to the kernel (Theorem 26.1) and proves $`D_n=O(n^{1-2\gamma}\log n)`$ (Proposition 26.2).
  It gives a heuristic for the exponent and names one doubtful step, the comparison with the tree on the near-critical giant (section 29.1).
- Public issue #18150 (fykuang02, partial result) gives a reduction to the forest of fully retained kernel edges, with the bounds $`\beta/n`$ and $`n^3(\log n)^2/\beta^2`$ up to constants.
  It states that the square-root exponent remains open. Nothing from it is used here.
- New here: the square-root exponent on the weighted kernel, both bounds, for all $`0\lt \gamma\lt 1/3`$. The comparison of Lemma 1.2 is a short replacement for the known reduction.
- Used from others: Proposition 4.2 of arXiv:2410.16830v4, Theorem 2 of arXiv:0906.1839, Theorem 2.3 of arXiv:0707.1786,
  Theorem 2.2 of arXiv:2311.01808 (Cheeger bound), and the bumping argument of the thesis (Lemma 20.3, proof included).

## What stays open

The factor $`n^{o(1)}`$ is not made explicit. Logarithmic factors, constants, the scaling limit and the end points $`\gamma=0`$ and $`\gamma=1/3`$ are not treated. The proof has not been refereed.
