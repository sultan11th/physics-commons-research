# PC-10484: the answer is no. A four-qutrit state with geometric entanglement 11/12

**Question.** Does $`G(\psi)\le 8/9`$ hold for every normalized state in $`(\mathbb C^3)^{\otimes4}`$? **Answer: no.**

The state $`\psi=\frac{1}{\sqrt{12}}\sum(\delta_{ac}\delta_{bd}-\delta_{ad}\delta_{bc})|abcd\rangle`$ (12 amplitudes $`\pm1/\sqrt{12}`$, listed in `state.json`)
has largest squared product overlap exactly $`1/12`$. So $`G(\psi)=11/12\gt 8/9`$. The proof takes a few lines: the overlap amplitude is
$`(a\times b)\cdot(c\times d)/\sqrt{12}`$, and Cauchy-Schwarz with the Lagrange identity bounds it by $`1/\sqrt{12}`$.

## Claims

1. $`G(\psi)=11/12\gt 8/9`$. Every unit state within Euclidean distance 0.044 of the unit vector $`\psi`$ also has $`G\gt 8/9`$.
2. For $`T_t=e^{it}\delta_{ac}\delta_{bd}-e^{-it}\delta_{ad}\delta_{bc}`$ in any local dimension $`d\ge2`$ the largest squared overlap is
   $`\sec^2t/(2d^2-2d\cos2t)`$ for $`|t|\le45^\circ`$ and $`4\sin^2t/(2d^2-2d\cos2t)`$ for $`45^\circ\le|t|\le90^\circ`$. For $`d=3`$, $`G\gt 8/9`$ holds exactly for $`|t|\lt 45^\circ`$.
   At $`d=2`$, $`t=30^\circ`$ the state is the Higuchi-Sudbery state (known value $`7/9`$).
3. Among all states $`x\,\delta_{ac}\delta_{bd}-y\,\delta_{ad}\delta_{bc}`$ the largest $`G`$ is $`1-1/(2d(d-1))`$ for $`d\ge3`$ and $`7/9`$ for $`d=2`$.
4. $`\psi`$ has the largest $`G`$ among all four-qutrit states antisymmetric in parties (1,2) and in parties (3,4), and it is the only one up to local unitaries.
5. $`\psi`$ is a strict local maximum of $`G`$ on the whole state space, modulo local unitaries. This claim rests on exact computer ranks and gives no radius.

Proofs are in `proof.md`. The ranks for Claim 5 are computed exactly by `verify.py`, at rational points from its seeded generator.

## Reproduce

`python3 -I verify.py` (about 30 seconds on one core, needs numpy and sympy). It prints one line per claim and exits 0 only if all pass. The saved output is `check_output.txt`.

## What is new and what is not

- The bound $`8/9`$ was conjectured in arXiv:2508.04777 (Section III.1 and Appendix C.2), based on the numerical search of arXiv:2210.13475. arXiv:2506.15609 calls $`8/9`$ the largest possible value. Table 2 of arXiv:1710.02267 lists the same value (distance 1.1547) as the best found for four qutrits. The distance for $`\psi`$ is 1.1927. Claim 1 refutes this.
- The vector itself is not new. It appears for every $`d`$ in Zenodo record 25265415 (16 December 2026), as part of a study of LOCC conversion. We found no product overlap for it there.
- The closest earlier computation is Proposition 21 of arXiv:1002.2511. For two parties it gives the largest product overlap $`1/(d(d-1))`$ of the antisymmetric Werner state. $`\psi`$ is a purification of that state for $`d=3`$ with the purifying system split in two, and the split costs another factor 1/2.
- On the mathematics side, Theorem 1.5 of arXiv:1803.09788 bounds the least squared spectral norm of a unit tensor from above. For $`3\times3\times3\times3`$ tensors it gives only 0.54 (our evaluation), far above $`1/12`$.
- New, as far as our search shows: the refutation, the exact value $`11/12`$, and Claims 2 to 5 for $`d\ge3`$. No novelty is claimed for $`d=2`$, or for the value $`23/24`$ at $`d=4`$, which arXiv:2210.13475 already reached with another state.

## What stays open

The maximum of $`G`$ over all four-qutrit states is not determined. The general bound in Eq. (18) of arXiv:1710.02267 gives an overlap of at least $`1/27`$, so the maximum lies between $`11/12`$ and $`26/27`$. We do not claim that $`11/12`$ is the maximum. Two heuristic searches found nothing better:

- `src/search.py`: 562 runs from random starts (some cut off by the time limit), best overlap 0.08848, which is worse than $`1/12=0.08333\ldots`$ (raw values in `runs/search_random.log`).
- `src/symsearch.py`: 6621 runs inside random symmetric subspaces, best overlap 0.083335. Of these, 25 end below 0.0834, 91 end below 0.084 and none ends below $`1/12`$ (`runs/search_symmetric.log`).

The first search never reached $`1/12`$, so it can miss good states.

## Files

`proof.md`, `verify.py`, `check_output.txt`, `state.json`, `sources.md`, `log.md`, `result.json`.
In `src/`: `search.py SEED SECONDS OUTDIR`, `symsearch.py SEED SECONDS search.py OUTDIR`, and the exploratory scripts `theta.py`, `kernel.py`, `limitset.py`, `rank_exact.py`.
