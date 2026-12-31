# Two illuminated intervals are optimal at every thermal length (PC-91571)

**Answer: yes, for every finite thermal length.** For every $`\ell\gt 0`$ the minimum of $`A_c`$ over all balanced masks is attained by a mask with exactly two illuminated intervals. Every optimal mask has this form, up to null sets. Up to reflection one interval starts at a clamp.

The proof is computer-assisted. The lemmas are proved in `proof.md`. They reduce the statement to finitely many strict inequalities. `verify.py` checks these inequalities in ball arithmetic on 1 + 305 + 118 boxes that cover all $`\ell\gt 0`$.

## Claims

Each claim rests on the lemmas of `proof.md` and on the inequalities tested by `verify.py`. PASS means that the inequalities hold on all boxes of the claim and that the boxes have no gap.

1. For every $`\ell\in(0,0.002]`$ each optimal mask has at most two intervals. One test covers all these lengths.
2. For every $`\ell\in[0.002,1]`$ each optimal mask has at most two intervals (305 boxes).
3. For every finite $`\ell\ge1`$ each optimal mask has at most two intervals (118 boxes in $`\ell^{-2}\in(0,1]`$).
4. So the answer is yes for every finite $`\ell\gt 0`$.
5. The number of intervals is exactly two, and up to reflection one interval starts at a clamp. The other interval ends before the other clamp for $`0.002\le\ell\le0.120`$ and touches it for $`\ell\ge0.138`$.

The same holds in the larger class of relaxed masks $`0\le m\le1`$.

## Method

An optimal mask is compared with an explicit two-interval mask at the same $`\ell`$. A loss functional and the orthogonal part of the mode vector bound the distance to any better mask. This shows that every optimal mask is close to the explicit one. The switching function of the optimal mask is then known with a small error, and its sign changes are counted. For small $`\ell`$ the comparison is made with temperatures. For large $`\ell`$ everything is rescaled by $`\ell^2`$ near the clamps, and the limit $`\ell\to\infty`$ is a regular end of the first box.

## Reproduce

`python3 -I verify.py` in this folder. It takes about 45 seconds on one core and needs numpy and mpmath. The output is stored in `check_output.txt`. The program also runs negative controls with wrong inputs, which must be rejected.

- `cover.json` is the list of boxes with the reference cuts. `src/make_cover.py` is the search that found it. The checker does not use the search.
- `src/audit.py` and `src/audit_masks.py` test the enclosures and the inequalities with other formulas at 40 digits, with a finite difference solution and with random masks. Outputs are in `runs/`.
- `src/crosscheck.py` optimises the two cuts in floating point and compares with three published numbers: the bracket 481000 to 483000 for the minimum of $`A_c`$ at $`\ell=1`$ (issue 15857), the bracket 326565 to 326567 for the limit of $`\ell^{-8}\min A_c`$, and the bracket 0.5235 to 0.5236 for the limit of the width ratio (both from the note thermal.md of the proposers). All three agree. The program also prints the values for the stored reference cuts. These cuts are not optimal (width ratio 0.5231), and the proof does not need optimal cuts.

## Earlier results and what is new

- The closest earlier result is by Yohtaro Soga (issues 15857 and 15860, identical texts). It proves two intervals for all sufficiently small and all sufficiently large $`\ell`$, without explicit cutoffs, and in five narrow bands around $`0.08`$, $`0.10`$, $`0.12`$, $`0.2`$ and $`1`$. The comparison through a loss and an orthogonal part comes from there.
- New here: all $`\ell\gt 0`$ without gap, the range $`0.120`$ to $`0.138`$ where the second interval reaches the clamp, and explicit ranges for the contact with the clamp. The new tools are approximate reference masks, a stability argument that needs no exact optimum, a multiplier for the reflection, and a treatment of both unbounded ends with explicit constants.
- The formula for the objective, the balance weight and the existence of an optimal mask are in the notes of the proposers (Zhang and Cui). They are proved again in `proof.md`. The case without diffusion is solved there too.
- The mechanical model is due to Zmyślony, Khan and Biggins (arXiv:2601.06598). That paper has no diffusion.

## What is not claimed, and what is trusted

- Uniqueness of the optimal mask up to reflection. The earlier result has it in its ranges. It is not proved here for all $`\ell`$.
- Exact values of the optimal cuts. The cuts in `cover.json` are reference values.
- The exact length at which the second interval reaches the clamp. It lies between $`0.120`$ and $`0.138`$ if the change happens once, and nothing is claimed about contact inside this range.
- A proof free of any trust in the machine. The checker trusts double precision arithmetic with rounding to nearest (IEEE 754) in numpy. It uses no library function for sin, cos or exp in a bound. Its own routines have error bounds proved in Section 7 of `proof.md`.
