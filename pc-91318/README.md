# The energy-gap coefficient of a Dolinar receiver on a mean displacement budget

**Result.** The limit exists, and

```math
\lim_{B\to\infty}R(B)=R_\infty=\tfrac18e^{8W(0)-1},\qquad 0.95692176912\le R_\infty\le0.95692176913 .
```

Here $`W`$ is the unique solution on $`x\gt 0`$ of

```math
W'(x)=\max_{z\ge x}\frac{W(x)-W(z)-(z^2-x^2)^2/16-1}{x+z},\qquad W(x)+\tfrac12\ln x\to0\ (x\to\infty),
```

and $`0.3794259881068\le W(0)\le0.3794259881073`$. The brackets converge: with the equation cut at $`n`$ the error is at most $`1/(8n^4)`$ (`proof.md`, end of Section 6), and checked certificates with $`X=8,16,32`$ give nested intervals (`runs/brackets.txt`). This settles the question as asked. The liminf and the limsup are equal.

## Claims
1. **Limit theorem.** $`R(B)\to\frac18e^{8W(0)-1}`$. The lower bound covers every bounded predictable feedback rule. The same constant holds for every signal energy $`T`$ in place of $`1`$, with $`e^4`$ and $`e^{-4}`$ replaced by $`e^{4T}`$ and $`e^{-4T}`$. Proved in `proof.md`, Sections 1 to 5. The program checks exactly the algebraic identities used there, not the limit itself.
2. **Limit equation.** $`W`$ exists and is unique, and $`-\frac12\ln x-\frac1{8x^4}\le W(x)\le-\frac12\ln x-\frac1{8x^4}+\frac5{16x^8}`$ for $`x\ge1`$. Proved in `proof.md`, Section 2. The program checks exactly the polynomial inequalities of Lemma 4.
3. **Enclosure.** The printed intervals for $`W(0)`$ and $`R_\infty`$. Computer-assisted proof with integer arithmetic, from `certificate.json` and Lemma 9.
4. **Optimal receivers.** An explicit feedback rule attains the limit, and its normalized excess error tends to $`\frac18`$. Proved in `proof.md`, Sections 4 and 5. The program tests this in floating point only, in two ways. The table of $`J`$, $`b`$ and $`R`$ uses the exact jump map, intensity and loss formula of the original model, but it replaces the time by the value with $`1-e^{-4t}=x^2`$. This proxy holds in the mean up to the loss and is an approximation for small $`\epsilon`$. The simulation at $`\epsilon=0.03`$ draws the sign, uses the two click likelihoods and the true time of each path, and has no proxy. It checks the energy, the posterior mean and the loss integral of Lemma 1. It does not count decision errors, because their noise is far larger than the excess error. `src/likelihood_many.py` repeats it with 4.8 million paths at each of three values of $`\epsilon`$ (`runs/likelihood_many.txt`). The table and the simulation differ in $`J`$ by about $`0.05\epsilon^2`$ at $`\epsilon=0.05`$ and agree within the statistical error at $`\epsilon=0.01`$.

## How the proof works
The function $`\frac14\ln(e^{4(1-t)}-1+x^2)+W(x/\epsilon)-\frac12\ln\epsilon`$ of time and posterior mean is an approximate solution of the control problem on the whole time interval. For every policy the error in the control inequality is integrable and vanishes in the limit. A scale change in $`\epsilon`$ then gives a one-parameter family of lower bounds, and the best one matches the explicit receivers.

## Reproduce
`python3 -I verify.py` in this folder takes well under a minute on one core. Claims 1 to 3 need only the standard library, claim 4 needs numpy. The output is in `check_output.txt`.
`src/solve.py 32 4 18 certificate.json` makes the certificate (mpmath, about 15 seconds). It is not part of the proof.
`src/brackets.py verify.py CERTIFICATE...` checks further certificates from `src/solve.py`. Those for $`X=8`$ and $`16`$ (`runs/cert_8.json`, `runs/cert_16.json`) were made with `solve.py 8 4 14` and `solve.py 16 4 16`.
`src/independent_test.py certificate.json` repeats the main inequalities on random points with 50 digits (`runs/independent_test.txt`). It shares no code with the checker.

## Earlier results
The closest earlier result is the note of Zhang and Cui that poses the question (https://github.com/DelicateNorman/dolinar-energy-gap). It proves $`0.202\lt \liminf R\le\limsup R\lt 1.075`$ (1.0736 with a tuned parameter) and leaves the limit open. We use its posterior equations, its scale $`e^{-8B}`$ and the ideal continuation $`u=1/x`$. New here are the existence of the limit, the reduction to $`W`$ with a lower bound for all policies, the value with its enclosure, and receivers that attain it. The divergence of the ideal field at equal priors is already in Dolinar's 1976 thesis.

## What stays open
A rate of convergence, certified values at a given finite $`B`$, a closed form for $`W(0)`$, dark counts, inefficiency, delay, unequal priors, and the sharp constant for a strict cap on every record.
