# The third coefficient of the modified two-neighbour bootstrap model

**Result.** Conjecture 8.2 of Hartarsky, Maura and Teixeira (arXiv:2612.27602) holds, and the constant is explicit. With $`a=\sqrt{2+\sqrt2}`$ and
$`D_p=\sqrt p\,[\lambda_1/p-\lambda_2\log(1/p)/\sqrt p-\log\max(1,\tau)]`$, $`D_p`$ converges in probability as $`p\to0`$ to

```math
c=a\Big[1+3\log2-\tfrac1{\sqrt2}\log(1+\sqrt2)+\tfrac12\log\tfrac{a-\sqrt2}{a+\sqrt2}-\tfrac1{2\sqrt2}\log\tfrac{a-1}{a+1}\Big]=3.46559872552\ldots
```

This is strictly larger than $`\lambda_3=3.27482177\ldots`$ The difference is $`0.19077695\ldots`$ As a secondary result, outside the question and with a shorter proof, the same method gives Conjecture 8.1 there: in the local model the constant is exactly $`\lambda_3`$.

**Open statement addressed.** The question asks whether there is a finite constant $`c\gt \lambda_3`$ with $`D_p\to c`$ in probability. The answer is yes.

## Claims

1. **Main theorem.** $`D_p\to c`$ in probability, with the closed form above and $`c-\lambda_3\gt 0.190776`$. (Proof: `proof.md`, Sections 5 to 10. The enclosure of $`c`$ is checked in rational interval arithmetic.)
2. **Crossings at scale $`1/\sqrt p`$.** The leading order of the probability that a filled rectangle grows by $`k`$ columns and $`l`$ rows is the coefficient of $`\alpha^k\beta^l`$ in $`1/(m^2-4mJ+2J^2)`$, where $`m=(1-x\beta)(1-y\alpha)`$ and $`J=J(\alpha\beta)`$ counts
   $`\oplus`$-indecomposable separable permutations. (Lemmas 2.1, 2.2. Checked by exact enumeration for $`k+l\le6`$, $`l\le k\le4`$.)
3. **Counting bound.** A weighted count of all minimal filling sets, including non-separable ones, is at most $`\sqrt2-1`$. (Lemmas 4.1, 4.2. Checked exactly on all boxes up to 4 by 4.)
4. **Potential.** $`\Phi(x,y)=2L(m)+2m\log m-x\log x-y\log y`$ with $`m=(x+y)/2`$ is superadditive and its gradient is admissible for the generating function in claim 2. (Lemma 3.2. Tested on random points.)
5. **Large scales.** From side $`MN`$ up to side of order $`\log(1/p)/p`$ the full model gains nothing over the local one up to a factor $`e^{o(N)}`$, $`N=p^{-1/2}`$, after $`p\to0`$ and then $`M\to\infty`$. (Sections 7 to 9. The two combinatorial lemmas behind the reduction, 9.2a and 9.2b, are tested by brute force on random configurations, and the analytic inequalities are tested numerically.)
6. **Local model (secondary result, shorter proof).** This is not part of the question, and claims 1 to 5 do not depend on it. For the local modified model the third coefficient converges to exactly $`\lambda_3`$. (Section 11. The local crossing count is checked exactly for $`k+l\le6`$.)

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, about 15 seconds. It prints one line per claim and exits with 0 only if all pass. Every claim has a negative control. Output: `check_output.txt`.
The program checks the constant, the combinatorial identities and the inequalities used. The convergence statements themselves are proved in `proof.md`.

## What the proof relies on

Everything up to side a large constant times $`1/\sqrt p`$ is proved here. From there to side of order $`\log(1/p)/p`$ the proof uses named results of arXiv:2612.27602, listed as (I1) to (I5) in `proof.md`, Section 0. That paper is a preprint of 16 December 2026, and version 1 was used.
Input (I4) is not a numbered statement there. It is established inside the proof of Proposition 6.1, and Section 8 of `proof.md` says step by step where. The decomposition into two rectangles and the inclusion used in the reduction to double-local growth are proved in `proof.md` (Lemmas 9.2a, 9.2b).
If one of these inputs had to be corrected, the corresponding step in Sections 8 or 9 would need the same correction.

The proof is long and has not been read by a specialist. The parts that most deserve a slow second reading are Proposition 5.1 and Lemma 9.2.

## Independent numerical evidence (not part of the proof)

This is weak evidence. At $`N=64`$ the estimate is still about $`0.09`$ below the predicted limit, several standard errors, so the table shows a trend and does not confirm the limit.

`src/ti.c` estimates $`\log I`$ of an $`n`$ by $`n`$ box at $`p=1/N^2`$ by thermodynamic integration with a Markov chain. The predicted limit of $`(\log I+2n\log N)/N`$ for $`n=N`$ is $`2L(1)=1.9406`$ in the full model and $`1.6916`$ in the local model. For $`n=2N`$ it is $`4.4144`$ and $`4.1007`$.

<!-- table -->
| n | N | runs | estimate of (log I + 2n log N)/N | standard error |
|---|---|---|---|---|
| 8 | 8 | 1 | 1.2915 | 0.0031 |
| 16 | 16 | 2 | 1.5859 | 0.0030 |
| 24 | 24 | 1 | 1.6855 | 0.0061 |
| 32 | 32 | 2 | 1.7427 | 0.0076 |
| 48 | 48 | 1 | 1.8026 | 0.0160 |
| 64 | 64 | 3 | 1.8532 | 0.0154 |
| 16 | 8 | 1 | 3.5881 | 0.0110 |
| 32 | 16 | 1 | 3.9573 | 0.0291 |
| 64 | 32 | 1 | 4.3328 | 0.0808 |

Runs for the same box are averaged with inverse-variance weights. The standard errors come from block averages and do not include a possible bias of the integration rule. The values rise with N. For n = N they pass the limit of the local model and stay below the limit of the full model.
<!-- end -->

## Closest earlier result

Theorem 1.1 of arXiv:2612.27602 gives $`\lambda_3-p^{1/20}\le D_p\le C`$ with high probability. Its Remark 8.3 explains by a count of permutations why a constant above $`\lambda_3`$ is expected. New here are the convergence, the strict inequality with full proof, the closed form of the constant, and the convergence in the local model.

## What stays open

No rate of convergence is given. The analogous questions for other models are not treated.
