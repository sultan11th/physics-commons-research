# PC-91204: the least reverse bending selects one universal main field

**Answer: yes.** There is a single continuous positive function $`f_*`$ on $`[0,1]`$, equal to one on $`[0,t_*]`$ and strictly decreasing on $`[t_*,1]`$, such
that every feasible sequence with $`R\to\infty`$ and $`\alpha=a_R+o(1/R)`$ has $`f_R\to f_*`$ in $`L^2(0,1)`$.

Certified constants: $`d_*=\lim Ra_R\in[0.249134,0.249156]`$, $`t_*\in[0.704858,0.704934]`$, $`f_*(1)\in[0.159593,0.159612]`$.

## Idea

The question reduces to the minimizers of a limit problem on $`(0,1)`$. Every minimizer solves a second order system and is fixed by three numbers
$`(z_0,P_0/z_0,b)`$. New a priori inequalities confine them to a small region. An interval subdivision then excludes everything outside a cube of radius
$`0.005`$. In the cube the residual map of the boundary conditions is injective, and a sign argument gives the shape.

## Claims

1. A priori facts: $`0.13\lt d_*\lt 0.2492`$ (exact rational witness for the upper bound), and every minimizer has its parameters in $`[0.25,1.05]\times[0,0.5]\times[0.14,3.1]`$.
2. Every minimizer has its parameters in the cube of radius $`0.005`$ about $`(0.26693926,0.34958235,0.37270626)`$. Certificate: `exclusion_tree.txt`, 9107 boxes.
3. The residual map is injective on that cube, so the limit problem has exactly one minimizer.
4. On the cube the cap is active on one initial interval only, and the profile is strictly decreasing afterwards.
5. Enclosures of $`d_*`$, $`b_*`$, $`t_*`$, $`f_*(1)`$ and of the start values.
6. The theorem above. It follows from claims 1 to 5 and the reduction proved in `proof.md`, Sections 1 to 4.

Claims 1 to 5 are checked by `verify.py`. The reasoning that connects them is in `proof.md`. The line for claim 6 in the output only says that all parts passed.

## Reproduce

    python3 -I verify.py

About 45 seconds on one core. It needs numpy. It prints one line per claim and exits with 0 only if every claim passes and every negative control is rejected.
The stored output is `check_output.txt`.

## Files

- `proof.md`: full proof.
- `verify.py`, `exclusion_tree.txt`: checker and certificate. The checker does no search.
- `src/gen.cpp`: the search that produced the certificate (plain doubles, not part of the proof).
- `src/cross_check.cpp`: a second program for claim 2 with its own subdivision, hardware directed rounding and bisection for the roots. It reads no certificate.
- `src/random_test.py`: float tests (random starts for the limit problem, finite differences against the enclosed Jacobian, root enclosures at 50 digits). It needs scipy and mpmath.
- `runs/`: outputs of these programs.

## Relation to earlier work

The closest earlier result is the note by X. Zhang and Z. Cui attached to the proposal of this problem. It contains the reduction, existence and the
stationary system, and it leaves uniqueness and the contact set open. We prove the reduction again in full. Uniqueness, the shape and the enclosures are new.

## What stays open

Nothing of the stated question. Not treated: a rate for $`f_R\to f_*`$, the second order term of $`a_R`$, and a proof of uniqueness without a computer.
Two sources could not be opened: the paper of Nagaoka and Wrulich, NIM A 575, 292 (2007), on emittance minimization by field variation, and a Fermilab talk by Ho.
Nothing seen in the works that cite the former suggests a uniqueness theorem.
The result is about the ideal half-cell drift model of the statement.
