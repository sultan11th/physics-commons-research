# Masses 1 and 2 can give exactly the same velocity-delay map

**Answer: yes.** Take all mass-1 orbits at one radius $`r_0=7/5`$, with $`a^2=h`$ of density $`2(H-h)/H^2`$ on $`(0,H)`$ and $`H=1/2500`$. For every mass $`M\ge2`$ there is a probability law of $`(r,a)`$ on $`[1,2]\times(0,1/2]`$ whose map at mass $`M`$ is identical to this one, with $`E V^2=1/21000\gt 0`$. The case $`M=2`$ answers the question. For every pair of different masses there are such laws (with a smaller $`H`$ if the ratio is below 2).

## Idea

In delay $`q`$ and squared velocity $`u=V^2`$ an orbit is an arc of the parabola $`u=h-k(q-r)^2`$ with $`k=m/r^3`$. The claim says that one family of wide parabolas is a positive superposition of narrower ones on $`u\gt 0`$. The mass-$`M`$ density is written as $`N=Sg`$, an integral of an unknown analytic function $`g`$ over imaginary shifts of $`q`$. A contour argument (Stokes) turns the matching condition into a Volterra type recursion for $`g`$ with an explicit kernel, which comes from the cubic $`v+wv^3=1`$. A Cauchy estimate proves convergence with explicit constants, and the leading term gives positivity.

## Claims

1. The reduction to parabolas and the changes of variables are exact identities (symbolic check).
2. The conditions (C1) to (C7) of proof.md hold for all $`M\ge2`$ with $`H=1/2500`$, $`R=1/20`$, $`L=18`$ (rational arithmetic, rounded outward). With the written proof this gives convergence, positivity and equality of the maps. Side cases with other constants: $`M\ge3/2`$ and $`M\ge11/10`$.
3. The series solution satisfies the matching equation exactly in rational arithmetic through weight 10 for $`M=2,5,10,5/4`$. This check does not use the contour lemma. It is a finite-order check. The combinatorial inequality behind the convergence proof (Lemma 6) is also tested exactly on a finite range.
4. In the original variables $`(r,a,\phi)`$, 54 scaled mixed moments agree within $`10^{-11}`$ for $`M=2,5,10,101`$ (floating point, a test and not a proof).
5. The orbits are allowed: radii in $`[1.372,1.428]`$ and $`0\lt a\le1/50`$. The checker derives these bounds from the formula for the support and compares them with the quadrature nodes of claim 4. The width is $`E V^2=1/21000`$ and $`E[QV^2]=1/15000`$ (exact).

Negative controls: a wrong vertex curve, a too large $`H`$, a too large $`R`$, a wrong sign in the recursion, and mass 2.02 in place of 2 are all rejected.

## Reproduce

`python3 -I verify.py` (needs numpy and sympy, runs in seconds). Its output is in check_output.txt. Optional: `python3 -I src/extra_checks.py` (needs mpmath too) tests the bounds at random parameters and the contour lemma pointwise. `python3 -I src/example.py` prints the first coefficients of the mass-2 law.

## Closest earlier result and what is new

The closest earlier result is the proposers' note (DelicateNorman/kepler-echo-mass, commit 1535ab8, proof.md). It matches the law of $`W=QV^2`$ alone at masses 1 and 2, and any finite list of joint moments. It leaves the full joint law open in its section 7. New here: equality of the full joint law, for every mass $`M\ge2`$ at once, with explicit constants. The result agrees with the uniqueness theorems of that note, because the inclinations reach down to face-on and radius and inclination are dependent in the mass-$`M`$ law.

## What stays open

The largest common value of $`E[QV^2]`$ for masses 1 and 2 is not found. It is at least $`1/15000`$ by this construction and below $`3/40`$ by the proposers' note. The construction has narrow lines and a narrow range of radii. Nothing is claimed about wide lines, noise, or non-circular orbits.
