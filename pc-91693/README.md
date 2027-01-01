# PC-91693: the meandric crossing keeps a uniformly positive correlation with the endpoint height difference

**Answer: yes.** For every $`n\ge2`$, $`a_n\ge 9\cdot10^{-6}(1-1/n^2)`$, and $`a_1=1/2`$. Hence $`a_n\ge6\cdot10^{-6}`$ for every $`n\ge1`$ and $`\liminf a_n\ge9\cdot10^{-6}\gt 0`$.
The proof is complete and elementary and has no unproved assumption. The constant is explicit but far from sharp (simulations quoted in the discussion of the problem give 0.41 to 0.43, more than 40000 times larger). Sharpness is not needed for the question.

## Idea

1. The graph depends only on the matched up and down steps of the two walks. Given these, the numbers of unmatched down steps $`L_U`$, $`L_V`$ are independent and uniform.
2. Given the matched steps, the crossing $`A`$ is increasing in $`L_U`$ and decreasing in $`L_V`$, and $`V_m-U_m`$ is twice $`L_U-L_V`$ plus a constant. So the conditional covariance is at least
   $`(\min(p_U,p_V)+1)\Pr(A\mid M)\Pr(A^c\mid M)`$, where $`M`$ is the structure and $`p_U,p_V`$ count the unmatched steps.
3. Cut at the first minimum of $`U`$. The two sides are independent. A red crossing on the left side bounds $`\Pr(A^c\mid M)`$ from below. A green crossing on the right side bounds $`\Pr(A\mid M)`$ from below. Each has probability exactly 1/2 by duality when the blocks have odd length.
4. Two exact moment identities for the number of unmatched steps give the constant.

## Claims

1. **Theorem.** $`a_n\ge9\cdot10^{-6}(1-1/n^2)`$ for all $`n\ge2`$, $`a_1=1/2`$, so $`\liminf a_n\gt 0`$.
2. **Duality and re-signing.** Exactly one of the two opposite crossings of opposite colours occurs, for every length and both colourings. Given the matched steps, $`(L_U,L_V)`$ is uniform on a product set. For odd length the crossing has probability 1/2 also given $`(p_U,p_V)`$.
3. **Conditional covariance inequality.** $`E[1_A(V_m-U_m)\mid M]\ge(\min(p_U,p_V)+1)\Pr(A\mid M)\Pr(A^c\mid M)`$.
4. **Cut inequalities** at the first minimum of $`U`$ (Lemma 6), with the moment bound 0.0379 (Lemma 7).
5. **Corollary for the dynamics.** In the stationary chain of the problem, if $`c_n(t(n))\to1`$ for a sequence of times $`t(n)\ge1`$, even or odd, then $`\liminf\Pr(A_0\cap A_{t(n)})\ge1/4+(\liminf a_n)^2/2\gt 1/4`$. So for this chain no time sequence has both limits of Wei's Conjecture 3.
   The chain printed in Wei's paper differs from the one in the problem. It acts on walks with $`2n`$ steps, one more than the box, and has no idle move. The same conclusion is proved for it separately (Corollary 2, Section 6.1 of `proof.md`), with $`A`$ the crossing event of the problem. This claim uses the published theorem that the infinite noodle is unique.

All five claims are proved in `proof.md` for all sizes. `verify.py` certifies the constants exactly and tests the lemmas on all pairs of walks up to 9 steps and on random pairs up to 2001 steps. A PASS line means these finite tests, not the proof for all sizes.

## Reproduce

`python3 -I verify.py` (standard library only, about half a minute, one core). The output is stored in `check_output.txt`. `src/independent.py` (numpy, mpmath) is a second check with separate code, output in `runs/independent.log`.

## Closest earlier results and what is new

- Borga, Gwynne, Park, arXiv:2212.00534, Proposition 2.1, and Wei, arXiv:2610.03730, Eq. (2.2): $`\Pr(A)=1/2`$. No lower bound on $`a_n`$ was found in the literature or in public issues before this work was finished.
- The inequality that turns a lower bound on $`a_n`$ into a statement on the crossing at even times is part of the problem statement and its review thread (public issue #15997). It is used here with credit. The extension to odd times is new.
- New: the lower bound, the conditional monotonicity with its covariance inequality, the cut at the first minimum, and the swap lemma for odd times.
- The monotonicity is conditional on the matched steps. It does not answer the FKG question (Question 2.2) of arXiv:2212.00534.

A partial result on this problem by another contributor, public issue #18614 (posted 2027-01-01, 18:22 UTC, after this work was finished), proves that $`a_n\gt 0`$ for every n and that the limit inferior of $`(\log n)\ a_n`$ is above 1/300. That bound tends to zero. The bound here does not depend on n, so it settles the question. The two works are independent.

## What stays open

Nothing in the stated question. The value and the existence of $`\lim a_n`$ are not determined. The corollaries cover the chain of the problem and the chain printed in Wei's paper, not other update rules.
