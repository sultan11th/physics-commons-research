# One flux species and the charge-constrained quantum-double state (PC-13739)

**Question.** Can noise that creates pairs of one pure flux species $`(C,1)`$ drive a ground state of the quantum double $`D(G)`$, $`G`$ non-Abelian, to
$`\rho_e`$ (the normalized projector on $`A_v=1`$ for all vertices, no flux constraint) in the bulk? The source paper (arXiv:2506.04221v3, Phys. Rev. X 16, 041002) conjectures no:
"projecting onto the trivial charge pattern described by $`\rho^e`$ requires proliferating all flux types, rather than only a single flux species".

**Answer.** Yes, one species can suffice. For $`S_3`$ and the transpositions, strictly local ribbon noise (windows of 4 plaquettes) drives the ground state to $`\rho_e`$ on a sphere with $`N`$ plaquettes. Half the trace distance is at most $`(7/9)^m+6(5/9)^m`$ with $`m=\lfloor(N-1)/3\rfloor`$.
Here the fixed point is the limit of infinite time at fixed size, taken before the limit of large size. One round of noise at maximal rate ($`p=1/2`$, the usual meaning in the literature on single-edge noise), or a fixed time on a large system, is not covered. For commuting on-site noise the two notions agree. For ribbon noise they do not. So the conjecture is false for $`S_3`$ with local noise in this sense.

**Other groups.**

- For every $`G`$ it is necessary that the normal closure of $`C`$ is $`G`$. A class with this property exists if and only if $`G/[G,G]`$ is cyclic. So for $`D_4`$ and $`Q_8`$ one species never suffices.
- For every $`G`$ with such a class, ribbons of unbounded length give $`\rho_e`$ in the bulk. This noise is not local. One-sided ribbons of range $`r`$ come within order $`r^{-1/2}`$ of $`\rho_e`$ but never reach it exactly.
- In the model with unbounded length the least number of species is $`\max(1,d(G/[G,G]))`$. This is smaller than the number of all flux species for every non-Abelian $`G`$, so in that model the conjecture is false for every non-Abelian $`G`$.
- Exact bulk convergence with strictly local noise is proved for $`S_3`$ only.

## Noise model (the answer depends on it)

The jump operators are gauge-invariant ribbon operators of $`(C,1)`$, each creating one pair. The fixed point is the long-time limit at fixed size, then the size grows. Ribbons cross several edges. The rates do not matter in this limit, only the set of ribbons does.
With single-edge gauge-invariant noise $`\rho_e`$ is never reached, for one species or for all (public issue #8186). One round of single-edge noise that breaks the vertex constraints, as in arXiv:2409.12230, is also a different model. The evidence there for a robust memory is not contradicted.

## Claims

1. **Theorem A.** One-sided ribbons of species that together normally generate $`G`$, with any positive rates, on a path that fills a disc of any closed surface: for every gauge-invariant $`X`$ in a block of $`d`$ steps, $`|\mathrm{tr}(\rho_\infty X)-\mathrm{tr}(\rho_eX)|\le(2d(|G|-1)/\sqrt M+2|G|2^{-M})\|X\|`$. $`M`$ is the number of steps beyond the block, limited by the ribbon range. Ribbons of all lengths up to the size of the disc give $`\rho_e`$ exactly in the bulk limit. This noise is not local. Strictly finite range $`r`$ gives an error of at most order $`r^{-1/2}`$, uniformly in the system size. This error is never exactly zero for one-sided ribbons (Proposition A').
2. **Theorem B, necessity.** If the normal closure $`N`$ of the chosen classes is not $`G`$, every plaquette keeps its flux in $`N`$ under all ribbons of these classes, on any path. In $`\rho_e`$ this has probability at most $`1/2`$ up to an exponentially small term.
3. **Theorem B, counting.** The least number of species whose classes together normally generate $`G`$ is $`\max(1,d(G/[G,G]))`$, never all of them for non-Abelian $`G`$. By Theorem A this number suffices when ribbons of unbounded length are allowed. By claim 2 it is necessary for any ribbons.
4. **Theorem C.** $`S_3`$, transpositions, a sphere with $`N\ge5`$ plaquettes and a closed path that visits every plaquette once, consecutive ones sharing an edge. The noise has 17 ribbons in each window of 4 consecutive plaquettes. It is strictly local when the number of edges per plaquette is bounded (`proof.md` gives square-plaquette examples with $`N=2L^2`$). Then $`\frac12\|\rho_\infty-\rho_e\|_1\le(7/9)^m+6(5/9)^m`$, $`m=\lfloor(N-1)/3\rfloor`$. This is below $`1`$ from $`N=13`$ on and below $`0.00026`$ for $`N=100`$. For smaller $`N`$ the bound says nothing. The computed distance is about $`0.0873`$ for $`N=5`$ and $`0.0384`$ for $`N=6`$ (floating point, `src/small_sizes.py`, not part of the claim). The noise acts only on the $`N`$ edges that the closed path crosses. Adding further ribbons does not spoil the result. The proof needs the six ribbons per window that wind and overlap themselves.
5. **Lattice form.** The one-sided ribbons of Theorem A act as left multiplications in the loop coordinates of the proof. The 17 ribbons of Theorem C are gauge invariant and act only on edges of their 4 plaquettes. They have the explicit form of the table in `proof.md`. Six of them wind around a plaquette and cross one edge twice. Every ribbon creates exactly one pair of the species from a flux-free state.

Fusion products are included. $`C`$-ribbons on one path generate the projection that contains all flux species, and Theorem A covers every gauge-invariant local observable, so also the electric and dyonic sectors. $`\rho_e`$ contains only total charges that are trivial on the centre of $`G`$, which are the sectors that pure fluxes generate by fusion (compare arXiv:0810.0032, Theorem 1.1).

The full argument is in `proof.md`. The idea of Theorem A: in coordinates given by nested loops, one-sided ribbons are left multiplications and the ground state is the trace vector of the group algebra of $`G^n`$. So long flux strings are orthonormal and average out, and this forces the trace state on every finite block.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy, a few seconds, exit code 0 only if all claims pass). Output: `check_output.txt`.

- Claims 2, 3, 4 use exact arithmetic. Claim 4 checks `certificate_s3.json` without repeating the search (`src/make_certificate.py`). The step from these finite facts to all $`N`$ is the written proof.
- Claim 1 is a written proof. The program tests its identities on small instances ($`S_3`$, $`D_5`$, $`A_4`$). At these sizes the bound itself is larger than 1 and says nothing.
- Claim 5 is tested on random edge configurations with exact group arithmetic. The proof is Lemmas 2, 3 and 7. The 17 ribbons are tested in every window on the surface of a cube with 6 and with 24 plaquettes.
- Negative controls: 3-cycles of $`S_3`$, a corrupted certificate, ribbons without transport.
- `src/small_sizes.py` computes the limit state of Theorem C for $`N=5`$ and $`6`$ (results in `runs/small/`). It needs numpy and scipy and takes under a minute.
- `src/simulate.py` is an independent simulation (results in `runs/sim/`, statistical errors only). $`|G|\,P(y=1)`$ in the middle of the chain, which is 1 in $`\rho_e`$: $`S_3`$ transpositions 1.89, 1.40, 1.17, 1.09, 1.03 for $`n=2,\dots,6`$. $`S_3`$ 3-cycles 2.01 at $`n=5`$. $`D_4`$ with one class 2.11 and with two classes 1.20 at $`n=4`$.

## Closest earlier results

- Public issue #8186 (partial result, accepted): single-edge channels never give $`\rho_e`$, for one species or all, and the case $`D_4`$ on the kagome lattice. It leaves multi-edge ribbons open. That case is settled here.
- arXiv:2612.10362 treats weak noise and lists strong single-species flux noise as open.
- arXiv:2501.18079, Theorem 3: the least number of conjugacy classes that generate a finite group. The counting in claim 3 is a consequence of it. The link to $`\rho_e`$ is new.
- arXiv:0810.0032, Theorem 1.1: classification of the fusion subcategories of $`D(G)`$. At the level of fusion rules it contains the criterion that $`C`$ normally generates $`G`$. It says nothing about the noise dynamics.

## What stays open

Whether ribbons of bounded range that do not overlap themselves can replace the winding ones in Theorem C. Without the winding ribbons the computed distance is about $`0.0873`$ for $`N=5`$ and $`0.0528`$ for $`N=6`$, which is numerical evidence only. The time to reach the fixed point, and with it the other order of limits (one round at maximal rate, or a fixed time, on a large system). Exact convergence with strictly local noise for groups other than $`S_3`$. The optimal rate in Theorem A.
