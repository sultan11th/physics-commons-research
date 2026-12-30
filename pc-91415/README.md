# The weakest one-sided bond changes for half transmission

**Result.** $`B_*=\sqrt{2\log2}`$, with $`1.177410022\lt B_*\lt 1.177410023`$. The lower bound of the proposers is sharp. The infimum is attained: at $`B=\sqrt{2\log 2}`$ the maximal band-averaged entropy tends to $`\log2`$ along all lengths $`n`$. The previously known range was $`\sqrt{2\log2}\le B_*\le2\sqrt{\log2}`$.

**Idea.** Bonds are used in pairs with weakenings $`bh(1+F_m)`$ and $`bh(1-F_m)`$, where $`h=n^{-1/2}`$ and $`2b=\sqrt{2\log2}`$. The common part is removed by a change of the energy variable. The pair has no diagonal first-order term and couples the two waves with strength $`2bh|F_m|`$ at every momentum. The signal $`F_m`$ stays in $`[-1,1]`$ and is a sum of many overlapping chirps. All momenta outside a set of arbitrarily small measure meet exactly one of them in resonance, once. The crossing gives $`\log(1/T)\to2b^2|c|^2/w`$, where $`c`$ is the amplitude and $`w`$ the sweep width of that chirp. The chirps are chosen with $`|c|^2/w`$ close to one, so $`T\to1/2`$.

## Claims

1. Sum rule and lower bound: if the entropy tends to $`\log2`$ along some lengths, then $`B\ge\sqrt{2\log2}`$ (known, proved again in `proof.md`, Sections 1 and 2).
2. There are real trigonometric polynomials with $`|F|\le1`$, energy arbitrarily near one, total width below one and $`|c_a|^2/w_a\le1+o(1)`$ (Lemma 4, statement and method of proof from a 2026 OpenAI preprint, written out in full here).
3. The arcs swept by the chirps can be placed so that the part of the frequency circle covered exactly once has measure arbitrarily close to their total width (Lemma 5, new self-contained proof).
4. Transfer law: $`T\to\exp(-2b^2|c_a|^2/w_a)`$ for momenta in exactly one arc, and $`T\to1`$ for momenta outside all arcs, in both cases with at most finitely many exceptions (Theorem 6, new).
5. $`B_*=\sqrt{2\log2}`$, and the limit $`\log2`$ is reached exactly for $`B\ge\sqrt{2\log2}`$ (Section 7, new).

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, about 10 seconds). The output is in `check_output.txt`. The program checks the exact identities with rational arithmetic and tests the lemmas and the transfer law on finite instances, with negative controls. It does not replace the proof. The limit theorem rests on `proof.md`. The packing test covers three stages of the construction only. A numerical test of the full packing lemma is out of reach, because the number of blocks grows extremely fast from stage to stage. A second program with separate code is `src/independent.py`, output in `runs/independent.log`.

## Closest earlier results and what is new

- X. Zhang and Z. Cui, the proposers' analysis: both earlier bounds, the sum-rule argument, and the single-chirp crossing. Their Section 7 says: "Whether another modulation can attain the lower bound remains open." This is the statement settled here.
- OpenAI, *Asymptotically minimal maxima of real Littlewood polynomials* and *Ultraflat real Littlewood polynomials* (2026, unrefereed): the auxiliary polynomial together with its method of proof, and the idea of packing chirp arcs, for the linear problem of flat polynomials. The paper arXiv 2509.04212 claims that flat polynomials with signs do not exist. Our proof uses no result of either side.
- M. A. Kats, arXiv 2608.26633, a sum-rule lower bound on the thickness of broadband dielectric mirrors. It is similar in spirit (a fixed budget for the integral of the logarithmic transmission) but treats another quantity. Its optimized designs reach about twice the bound, and no matching construction is claimed.
- New here: the pair construction, the nonlinear transfer theorem for many overlapping chirps on the lattice, the packing proof without hypergraph theorems, the matching upper bound, and attainment at the threshold.

## What stays open

No rate in $`n`$ is given. The contacts exist for every large $`n`$, but the number of chirps grows very fast when the entropy target approaches $`\log2`$. The best $`S`$ for $`B\lt \sqrt{2\log2}`$ is not determined. The proof has not been refereed or formalized.
