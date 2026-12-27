# Every optimal Gaussian spring lattice has a mirror line

**Answer: the statement is true.** For every $`t\gt 0`$ the minimum of $`\mathcal F_t`$ over all area-one planar Bravais lattices equals the minimum over lattices with a mirror line. More is true: every global minimizer has a mirror line, so there are no nonsymmetric ties. For $`0\lt t\le1/4`$ every minimizer is rectangular. For $`t\ge1`$ the triangular lattice is the unique minimizer (this last part is issue #10376).

This is the second result on the problem. The first, issue #10376 by fykuang02, is an accepted partial solution for $`t\ge1`$. The present proof repeats that part with credit and adds the whole range $`0\lt t\lt 1`$.

The proof is computer assisted. The analysis is in `proof.md`. The finite checks are in `verify.py`.

## Claims

1. $`\partial_xF\gt 0`$ for all $`0\lt x\lt 1/2`$ when $`t\le.25`$ (all reduced $`y`$), and when $`(t,y)`$ satisfies $`t\le.30,y\ge.95`$, or $`t\le.35,y\ge1.11`$, or $`t\le.40,y\ge1.32`$, or $`t\le.45,y\ge1.65`$.
2. For $`.25\le t\le1`$ and $`y`$ up to Region I or up to the large-$`y`$ threshold, no shape with $`0\lt x\lt 1/2`$, $`|z|\gt 1`$ is a critical point, except possibly in a small neighbourhood of the triangle for $`t\in[.552,.5536]`$. A tree of 1526015 boxes certifies this.
3. In that neighbourhood the energy exceeds the energy of the square by more than $`6\cdot10^{-5}`$. For $`.45\le t\le1`$ and large $`y`$ it exceeds the energy of a mirror shape by more than $`.0049`$.
4. For $`t\ge1`$ the triangular lattice is the unique minimizer (argument of #10376, checked again with our own code).
5. The regions of claims 1 to 4 cover all $`t\gt 0`$ and all reduced shapes. This gives the full statement.

## Reproduce

Run `python3 -I verify.py` in this folder. It needs numpy and mpmath and reads `certificate.npz`. It takes about 6 minutes on one core. `python3 -I verify.py 8` spreads the tree over 8 processes. The output is in `check_output.txt`. Seven negative controls must be rejected.

* `certificate.npz`: one split or test code per tree node. The checker rebuilds every box and does not repeat the search.
* `src/gen_tree.py`: the search program that built the tree. Use `python3 src/gen_tree.py . tree.npz 8`.
* `src/random_test.py` and `runs/random_test_*.log`: an independent float test of the final statement at 50 random values of $`t`$, no violation.
* `src/test_part1.py`, `src/test_part2.py` with logs in `runs/`: float tests of each inequality of Section 1 and of the derivative, supremum and quadrature bounds of Section 3. No violation.

## Rigor

All interval operations use directed (outward) rounding. Matrix products and quadrature sums use proved error allowances (Section 6 of `proof.md`). The one library assumption is that exp, log and the trigonometric and hyperbolic functions are accurate to $`10^{-14}`$. Every entry of the complex ellipse tables is tested for five slabs by separate code. The arithmetic is not formally verified.

## What is new and what stays open

The closest earlier results are the proposal's note (all sufficiently small and all sufficiently large $`t`$, no explicit thresholds) and issue #10376 ($`t\ge1`$). The range $`0\lt t\lt 1`$ is new here. The question as stated is settled. Which mirror shape is optimal for $`\frac14\lt t\lt 1`$, and where the transitions lie, is not determined here.
