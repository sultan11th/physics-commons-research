# The minimum thrust of six particles is T_* = 0.5363465574181126...

**Result.** For six momenta in $`\mathbb R^3`$ with total momentum zero, the minimum of the thrust is exactly
$`T_6=T_*=0.53634655741811263267353775942910512174757717564675\ldots`$, so $`\tau_{\max}=1-T_6=0.46365344258188736732\ldots`$.
$`T_*`$ is the algebraic number defined by the isolated critical event with ten tied cuts. Explicitly, $`T_*=2/f(a_*,c_*)`$, where $`f`$ is the two-variable function in square roots of `proof.md`, Section 3.1, and $`(a_*,c_*)=(0.903770795146\ldots,\ -0.235880730956\ldots)`$ is its critical point. The minimiser is unique up to scaling, orthogonal maps and relabelling.
This is a computer-assisted proof of the whole question.

## Claims
1. The critical event exists. It is an isolated nondegenerate zero of an explicit 22 by 22 system (Krawczyk test, box half-width 1e-80). It is feasible, its thrust is $`T_*`$, and it agrees with the explicit two-variable form.
2. Local theorem. No other event whose directions all lie within 0.02 rad of the optimal directions has thrust at most $`T_*`$. The lengths are free in this statement.
3. The 490,188 leaves of the tree in `tree.txt.xz` cover every event in a canonical frame, and the 149 marked leaves lie in the ball of Claim 2 (for one of two labelled images).
4. In each of the other 490,039 leaves the normalised total length is below 3.7289322, which is below $`2/T_*=3.72893229\ldots`$. Each leaf is closed by weak duality.
5. Hence $`T_6=T_*`$, and the minimiser is unique up to symmetry.

## How to check
Run `python3 -I verify.py` in this folder. It needs numpy and mpmath and takes about 130 seconds on one core. It prints one line per claim and exits with 0 only if all pass.
The checker does not repeat the search. It reads the splits from the tree, computes its own multipliers for every leaf and tests an inequality that is valid for any multipliers, with explicit rounding margins.
The interval checks of Claims 1 and 2 are run twice, with an interval class written here and with the one of mpmath.

Optional second checker: `python3 -I src/exact_recheck.py . 7` rechecks all leaves in exact integer arithmetic with its own tree walk (about 30 seconds on 7 processes, about 4 minutes on one).

Controls that must fail do fail: the local test with zero weights, a truncated tree, and the exclusion test on the four leaves that contain the optimum.

## Files
- `proof.md`: the full proof. `verify.py`, `check_output.txt`: the checker and its output.
- `event.json`: the critical event and multipliers (130 digits) and the constants of the local theorem.
- `tree.txt.xz`: the tree, one line per root cell.
- `src/tree.cpp`: the search that built the tree. `src/event.py`: refinement of the event.
- `src/test_rounding.py`: random leaf certificates rechecked with 60 digits. `src/exact_recheck.py`: the second checker. `src/test_interval.py`: the interval class tested against mpmath. `src/small_degree.py`: search for a polynomial of small degree. `src/test_sound.py`: leaf bounds tested on events. `src/random_descent.py`: random descent on thrust. Logs are in `runs/`.

## What was known
The value was found numerically by Cacciari (arXiv:2512.04244). Zhang and Cui (the note linked in the proposal) defined $`T_*`$, proved a strict local minimum and $`0.5262\lt T_6\le T_*`$, and left $`T_6=T_*`$ open.
New here are the global lower bound and the uniqueness.

## What stays open
The minimal polynomial of $`T_*`$ was not computed. A numerical search found none of degree up to 20 with coefficients up to 1e12. Seven or more particles are not treated.

## Status of the problem
The problem is proposal 10652. It was still pending, without a permanent problem number, when this was written (2026-12-27). The answer refers to the statement in that proposal.
