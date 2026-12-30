# The helix stays the best static path up to its linear threshold for every b >= b*

**Result.** Yes. For every $`b\ge b_*=\sqrt{(\sqrt{17}-1)/4}`$ and every $`A\le A_{\rm lin}(b)=\pi\sqrt{(1+b^2)/(2b^2-1)}`$, every admissible path satisfies $`G_A[q]\le1/\sqrt{1+b^2}`$, with equality only for the helix. This includes $`b=b_*`$, $`A=A_{\rm lin}(b)`$ and paths of any amplitude.

A stronger statement is proved. For $`b\ge b_*`$ a nonconstant stationary path of amplitude parameter $`t\in(0,1)`$ can exist only when $`A^2\gt (1+t^4/2)\,A_{\rm lin}(b)^2`$. So up to the threshold the helix is even the only stationary path.

**Method.** Every nonconstant stationary path is described by two numbers $`(p,t)`$. The question becomes one inequality in these two variables. A combination $`H`$ of the threshold condition and the cutoff condition has no terms of order $`t^0`$ and $`t^2`$. Let $`\mathcal D`$ be the set of $`(p,t)`$ defined by (D0) and (D1) in `proof.md`. Outside $`\mathcal D`$ the inequality follows by hand (Proposition 6). On $`\mathcal D`$ interval arithmetic with proved error bounds shows $`H\gt 0`$. It uses a Taylor expansion with a Cauchy tail for $`t\le1/16`$ and a cover by boxes for $`1/16\le t\lt 1`$ (111220 boxes visited). A box is closed when $`H\gt 0`$ on it or when it is shown to contain no point of $`\mathcal D`$. The proof is computer-assisted.

## Claims

1. The exact identities behind the reduction to $`(p,t)`$ hold. (The reduction itself is Lemmas 1 to 5 of `proof.md`.)
2. $`H\ge0.0414\,t^4`$ for $`0\lt t\le1/16`$ and $`p_*\le p\le1`$, where $`p_*=(5-\sqrt{17})/2`$.
3. $`H\gt 0`$ at every point of $`\mathcal D`$ with $`1/16\le t\lt 1`$. In the cover, each box lies outside $`\mathcal D`$ by its position, or has $`H\gt 0`$, or has $`(3p_*-1)Z^2\gt 1+t^4/2`$, which also excludes $`\mathcal D`$ (421 boxes).
4. If a nonconstant orbit has mean slope $`B\ge b_*`$, then its $`A`$ satisfies $`A^2/A_{\rm lin}(B)^2\gt 1+t^4/2`$.
5. Theorem 1: the helix is the unique maximiser for all $`b\ge b_*`$ and $`A\le A_{\rm lin}(b)`$.
6. Negative control: with the cutoff $`0.85`$ in place of $`b_*`$ the inequality of claim 4 is false (certified orbits) and the cover fails.

Claims 2, 3 and 6 are proved by the program. Claim 1 is a symbolic check. Claims 4 and 5 rest on the written proof together with claims 1 to 3. The program adds one separate test for each. For claim 4 it tests the inequality directly, without $`H`$, by interval enclosures at 14700 grid points (78 of them needed 1024 instead of 64 quadrature nodes). For claim 5 it runs a floating-point search for a better path, which finds none. These two tests are not part of the proof.

## Reproduce

`python3 -I verify.py` (numpy, scipy, sympy, mpmath, about 20 to 40 seconds on one core). The expected output is `check_output.txt`.

Second proof that $`H\gt 0`$ on $`\mathcal D`$, in C++ with a different quadrature (about one minute of processor time). For small $`t`$ it gives positivity only, not the constant $`0.0414`$ of claim 2:

    g++ -O3 -ffp-contract=off -o second src/second.cpp
    sh src/run_second.sh ./second second.log

The recorded log is `runs/second.log`. `runs/second_control85.log` is the same program built with `-DCUT85` (wrong cutoff), which leaves boxes open as it should. `src/random_check.py` tests the final inequality in floating point on random parameters.

## Closest earlier result

X. Zhang and Z. Cui, "When can a rope outperform a helix?" (commit 1424e70c of github.com/DelicateNorman/helical-capstan-threshold), the note that poses the question. It proves optimality for all $`b`$ at $`A\le\pi/\sqrt2`$, optimality up to $`A_{\rm lin}`$ for all sufficiently large $`b`$ without an explicit bound, and failure before $`A_{\rm lin}`$ for every $`b\lt b_*`$. It also gives the reduction to $`(p,t)`$ and names the two-parameter inequality as a possible stronger conjecture. New here is the proof of that inequality, with a margin, and so the whole range $`b\ge b_*`$. With their result for $`b\lt b_*`$, the two thresholds coincide exactly for $`b\ge b_*`$.

A. Konyukhov (doi 10.1002/zamm.201300129) states that the curve of maximum tension on a rough orthotropic surface is a geodesic. Only the abstract was read here. According to the note above, that argument compares angles at fixed curvature and line element, which is a different comparison. The note's paths that beat the helix for $`b\lt b_*`$ show that it cannot settle the question here.

## What stays open

Nothing of the stated question. Not treated: the exact global threshold for $`b\lt b_*`$, and a proof of the two-parameter inequality without a computer.
