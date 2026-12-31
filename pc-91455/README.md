# Yes: the long-wave limit gives the largest peak-trough spacing error

**Question (PC-91455).** One-layer thermal phase curve, $`eT'=s\max(\cos\phi,0)-T^4`$, disk flux $`F`$ with the Planck factor $`B_b(T)`$, $`\Delta(e,b)`$ = largest departure of the peak-trough spacing from half an orbit. Prove or disprove $`\sup_{e\gt 0,b\ge0}\Delta(e,b)=\sup_{e\gt 0}\Delta(e,0)`$.

**Answer.** The equality is true. The proof is computer assisted and covers all $`e\gt 0`$ and all $`b\ge0`$. The common supremum is attained at some $`e\in[0.44,1.5]`$, and no point with $`b\gt 0`$ attains it.

## Claims

1. $`\Delta(3/4,0)\gt 23.0^\circ`$. The peak is in $`(26.5^\circ,26.6^\circ)`$ and the trough in $`180^\circ+(49.6^\circ,49.7^\circ)`$.
2. $`\Delta(e,b)\le23.0^\circ`$ for $`0\lt e\le0.03`$ and every $`b\ge0`$.
3. $`\Delta(e,b)\le23.0^\circ`$ for $`0.03\le e\le150`$ and every $`b\ge0`$, except on the strip $`0.44\le e\le1.5`$, $`0\le b\lt 1.4`$.
4. For $`0.44\le e\le1.5`$ and $`0\le b\le1.4`$ the peak and the trough are unique and $`\Delta(e,b)`$ decreases strictly in $`b`$.
5. $`\Delta(e,b)\le23.0^\circ`$ for $`e\ge150`$ and every $`b\ge0`$.
6. Claims 1 to 5 hold together, and three wrong inputs are rejected. With the reduction in `proof.md` this gives the theorem.

Why this is enough: outside the strip the error is at most $`23.0^\circ`$, below the value at $`(3/4,0)`$. On the strip a larger $`b`$ only lowers the error at the same $`e`$.

## The idea

The derivative of the flux is $`F_b'(A)=\int g(b/t)\,M_A(t)\,dt`$ with a measure $`M_A`$ of temperature levels that does not depend on $`b`$. The weight $`g(b/t)`$ is ordered (its ratio for two levels is monotone in $`b`$). So a sign of $`F_b'(A)`$ found at one $`b`$ carries over to all larger $`b`$, or to a whole interval of $`b`$, with an explicit loss. This removes the unbounded parameter $`b`$ without a tail estimate.
Two lemmas for all parameters place every global maximum in the afternoon quarter $`(0^\circ,90^\circ)`$ and every global minimum in the half $`(180^\circ,360^\circ)`$. On the strip the derivative of $`\Delta`$ in $`b^2`$ is bounded away from zero.

## How to reproduce

`python3 -I verify.py` inside this folder (Python 3 with numpy, about 5 minutes on one core, exit code 0 only if all claims pass). It reads `certificate.json`, the list of boxes found by a search (`src/search.py`). The checker does not rerun the search. The output is in `check_output.txt`.

`src/reference.py` is an independent solver. The tests `src/test_*.py` compare every kind of enclosure, single error terms on coarse grids, the two lemmas and the final statement with it on random parameters. `src/selftest.py` compares the kernel functions with 50 digit arithmetic. Logs are in `runs/`. No violation was found.

## What rests on what

- `verify.py` checks the finite computation behind Claims 1 to 5. The lemmas and the validity of each bound are proved in `proof.md`.
- The program uses double precision with explicit rounding allowances, not directed rounding. Section 10 of `proof.md` derives them under one assumption: the arithmetic follows the standard floating point model, with library functions (exp, expm1, tanh, sin, cos, log, power) accurate to $`8\cdot2^{-53}`$. A comparison of the kernels with 50 digit arithmetic agrees with this. All checks of Claims 1 to 5 also pass with every rounding allowance multiplied by 100 (`src/test_allowances.py`, logs `runs/allow_*.log`), so the result does not depend on the exact size of the allowances.

## What stays open

- The question is settled. The exact value of the supremum and of its $`e`$ is not determined here. The certified range is $`23.0^\circ\lt \sup\Delta\le24.50^\circ`$. An uncertified search gives about $`23.089^\circ`$ near $`e=0.75`$.
- Uniqueness of the extrema outside the strip is not claimed and not needed.

## Earlier results

- Zhang and Cui posed the question in a note (see `sources.md`). They give sharper enclosures at $`e=3/4`$, the limits $`e\to0`$, $`e\to\infty`$ and $`b\to\infty`$ without explicit cutoffs, and state that the global comparison is open.
- The closest earlier result is public issue #15371 (Zequn Xie): $`\Delta(e,b)\lt \Delta(e,0)`$ for all $`b\gt 0`$ when $`e`$ is sufficiently small, without an explicit cutoff, and a reversal at large $`e`$ for some $`b`$. It leaves the global question open. Our proof does not use it. The reversal agrees with the theorem, because at large $`e`$ all errors are below $`23.0^\circ`$.
- New here: the full comparison for all $`e`$ and $`b`$, explicit cutoffs at both ends, the level measure $`M_A`$ that does not depend on $`b`$ and its use for all $`b`$ at once, and the strict decrease in $`b`$ on the strip that contains the maximum. The ratio order lemma and the persistence of signs (Lemmas 3 and 4 of `proof.md`) are standard total positivity arguments and are not claimed as new.
