# No: exact simulation between complementary marginals does not force a positive trace-preserving map

**Result.** There is an explicit unit vector on $`A\otimes B\otimes E=\mathbb C^4\otimes\mathbb C^2\otimes\mathbb C^4`$ such that every finite measurement on $`E`$ is simulated exactly by a measurement on $`A`$, but no positive trace-preserving (PTP) map $`Q`$ gives $`(Q\otimes\mathrm{id}_B)(\rho_{AB})=\rho_{EB}`$. In the order $`A,E,B`$ one such vector is

1/2 |0,1,0> - 1/sqrt8 |1,0,0> + 1/sqrt8 |1,1,1> - 1/2 |2,0,1> + 1/sqrt8 |3,2,0> + 1/sqrt8 |3,3,1>

It is the member $`p=3/4`$ of a family $`\Psi_p`$, $`0\lt p\lt 1`$: with weight $`p`$ the isometry of the optimal 1 to 2 qubit cloner, with weight $`1-p`$ a flagged branch that hands the input to $`E`$.

This settles the question that arXiv:2611.25504 (End Matter, Section II) leaves open: "For unrestricted statistical models, an even larger separation—statistical simulation without any PTP map—is known [ 35 ] ; whether it can occur between complementary marginals remains open." It can.

A remark on the wording of that paper. After Eq. (21) its main text says "None of the reverse implications is true". The example it gives there separates simulation from completely positive maps only, and it has a PTP map. The paper has no example without a PTP map for complementary marginals, and its End Matter calls exactly this case open.

## Claims

1. The marginals of $`\Psi_p`$ and the adjoint maps have the form stated in Lemma 1, and $`\rho_B=I/2`$.
2. For $`3/4\le p\lt 1`$ every finite measurement on $`E`$ is simulated, by an explicit formula (Theorem 1).
3. The range is sharp in this family. For $`0\lt p\lt 3/4`$ an explicit four-outcome measurement on $`E`$ is not simulated (Theorem 2).
4. For $`0\lt p\lt 1`$ no positive map converts $`\rho_{AB}`$ into $`\rho_{EB}`$. Every PTP map misses by trace distance at least $`(1-p)/4`$. The witness is one inequality: a positive map gives entangled fraction at most $`3/4`$ of the weight on $`E_2`$, and $`\rho_{EB}`$ has the full weight (Theorem 3).
5. For $`2/3\le p\lt 1`$ the distance $`(1-p)/4`$ is attained, so it is the exact minimum. At $`p=3/4`$ it is $`1/16`$ (Theorem 4).

Trace distance means half the trace norm of the difference.

The answer "no" needs only claims 1, 2 and 4. Claims 3 and 5 are additions: they show that the range of $`p`$ is sharp in this family and that the distance bound is exact.

## Reproduce

`python3 -I verify.py` from this folder (Python 3 with sympy, a few seconds). It prints one line per claim and four negative controls. All arithmetic is exact. The program proves the algebraic identities. The statements about all measurements and all positive maps follow from these identities by the short arguments in `proof.md`. Saved output: `check_output.txt`.

`src/random_test.py` (numpy, a few seconds, output in `runs/random_test.log`) is an independent floating point test. It searches for simulating measurements without using the formula of the proof. It finds them at $`p=0.75`$ and $`0.80`$, and for the four-outcome measurement it stops at a negative eigenvalue at $`p=0.70`$ and $`0.60`$. It is a sanity check, not part of the proof.

## Closest earlier results

- arXiv:2611.25504 poses the question. It characterises simulation by statistical morphisms and gives an $`(8,4,4)`$ state with a PTP map but no completely positive one. New here: a state with no PTP map at all.
- arXiv:1409.5658 (Matsumoto) shows simulation without a PTP map for two commuting states against two pure qubit states. These two models are not complementary marginals of one pure state. New here: the separation under complementarity.
- arXiv:2204.08819 has positive unital maps on operator subsystems without positive extension. It does not treat simulation of measurements or complementary marginals.
- The cloner and its complement are known (arXiv:0909.3297, arXiv:2603.23628). They are used here as a building block.
- Public issue #15885 (posted 2026-12-31, partial result) treats a special class: a vacuum plus an excitation space, with two matched flagged sectors on each side. There simulation of one measurement already gives a completely positive conversion. The issue does not claim the general implication, and the general question stayed open after it. The present states are not in that class. This was checked against its definition, equation (1) of its solution file: there one input vector is sent to a vector of Schmidt rank 2 between $`A`$ and $`E`$, while here every input vector is sent to a vector of Schmidt rank 3 (end of `proof.md`). So the two results do not conflict. Nothing from that issue is used here.

## What stays open

The question as stated is answered. Not treated: whether smaller dimensions than $`4,2,4`$ are possible, and the exact distance for $`p\lt 2/3`$.
