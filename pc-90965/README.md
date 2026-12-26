# PC-90965: the limiting coupling contrast coefficient lies in [0.115515, 0.1155173]

(The problem was proposed in issue 8533 and accepted as PC-90965.)

For the arrowhead Hamiltonian $`H_N`$ of the problem, the limit of $`C_N/\log N`$ (natural log) satisfies

```math
0.115515=\frac{115515}{1000000}\ \le\ \lim_{N\to\infty}\frac{C_N}{\log N}=c_*\ \le\ \frac{1155173}{10000000}=0.1155173 .
```

The width is $`2.3\cdot10^{-6}`$. The question asks for at most $`10^{-4}`$. The lower bound holds for every admissible continuum pair $`(q,\rho)`$, with no symmetry assumption, and for arbitrary finite designs. The existence of the limit and its equality with $`c_*`$ are the theorem of the problem's source, which has not been refereed. The bounds on liminf, limsup and $`c_*`$ are proved here without it.

## Claims

1. An explicit trigonometric design with rational coefficients is a feasible pair with cost below 0.1155173.
2. Three explicit multipliers are nonnegative and make the Lagrangian strongly convex on all of $`L^2`$.
3. The dual bound at the two ends of each of three intervals of $`M=\|q\|_\infty`$ is at least 0.115515.
4. The three intervals are adjacent and cover every value of $`M`$ that is not trivial.
5. Together: $`0.115515\le c_*\le0.1155173`$. Eight wrong inputs are rejected.

The proof that these facts give the theorem, including both directions between finite $`N`$ and the continuum, is in `proof.md`.

## Method in brief

The cap $`q\le M`$ is the same as $`|H\rho-i\pi\rho|^2\ge\rho/M`$, and the edge budget gives cost $`\ge\frac M2\int\frac{2\rho}{1-4t^2}dt`$. A multiplier function $`\kappa\ge0`$ for the cap and a number $`\alpha`$ for $`\int\rho^2\le10/9`$ give a quadratic Lagrangian in $`\rho`$ alone. It is strongly convex when $`2\pi^2\sup\kappa\lt \alpha`$, which yields a lower bound from any trial density. The bound is concave in $`1/M`$, so two end points cover an interval.

## Reproduce

`python3 -I verify.py` (needs numpy, about 20 seconds on one core). Expected output: `check_output.txt`. The checker reads `lower_cert.json` and `upper_cert.json` and does not repeat the search.

- `src/gen_lower.py`, `src/gen_upper.py`, `src/sdp.py`, `src/bound.py`: the floating point search that produced the certificates (needs numpy and scipy).
- `src/independent_check.py`: second implementation that shares no code for the bounds. One part loads `verify.py` in order to test its enclosures against 50 digit values. Output in `runs/independent_check.txt`.

## Relation to earlier work and what stays open

The closest earlier result is the problem's source (Zhang and Cui, commit 75514f7c), with $`0.11385\le c_*\lt 0.11551718386`$. The new part is the lower bound and with it the enclosure. The upper end here is weaker than the published one by about $`1.2\cdot10^{-7}`$ and serves as an independent proof. The exact value of $`c_*`$ stays open. No rate of convergence in $`N`$ is given. The result concerns the limit. With a floor at 0.9 of the critical value the design is far from feasible for $`N\le4000`$, where $`(N+1)R_N`$ lies between 26 and 71 and still grows. The finite computations must not be read as feasibility at moderate $`N`$.
