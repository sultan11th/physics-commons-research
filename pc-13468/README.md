# Weak stability does not give local conjugacy on the small Julia set

**Answer: no, for every k >= 2 and every d >= 2.** The explicit cubic example below (Part I of the proof) alone settles the question as stated. Part II adds degree 2. There are weakly stable holomorphic families of degree d endomorphisms of P^k in which almost every parameter has no neighbourhood of maps that are topologically conjugate to it on the small Julia set.

The question is posed in Dujardin, arXiv 2109.04185, section 2.2.3: "As before, a remaining issue is whether this notion of weak $`J^*`$-stability implies structural stability on $`J^*`$."

Explicit example (k = 2, d = 3, |lambda| < 1/1000):

    F(z,w) = ( (25/6)(4z^3 - 3z),  (1 + (1+4z)/1000) w + w^2 + (1/3 + lambda) w^3 )

The parameter lambda_0 = (Y - 1/1000)/Y^2 - 1/3 with Y = 3 + i/1000 has no neighbourhood as in the question.

## Why

The line w = 0 is a saddle connection inside the small Julia set. Its multipliers a < 1 < b do not depend on lambda, and log a / log b is irrational. So the connection carries all real scales. Every conjugacy must then commute with multiplication by positive reals in the linearising coordinate at the repelling end. This forces equal moduli of the multiplier mu at a second repelling point of the same fibre. But |mu| varies with lambda.

## Claims

1. Degree d >= 3, all k >= 2: skew product families with the stated properties exist (Theorem 1). Proved in `proof.md`. The program checks the algebraic identity behind the nonconstant multipliers for symbolic d, and that the multiplier derivative is nonzero for d = 3 to 12 only. For all d this rests on the written proof.
2. The cubic example is weakly stable, and lambda_0 has no neighbourhood of conjugate maps (Theorem 2). Proved in `proof.md`. The program checks all constants and the enclosure of the critical orbits in exact arithmetic.
3. Degree 2, all k >= 2: the family (70z^2 - 35 + lambda w^2, (1 + z/1000) w + w^2), |lambda| < 1/1000, has the same properties (Theorem 3). Proved in `proof.md`. The program checks the constants of Lemmas 12 to 21.
4. Exact multipliers: mu(lambda_0) = 1999/500 + i/1000 in the cubic example, and mu'(0) lies between 3.72e-5 and 3.73e-5 in the quadratic one. Checked exactly by the program.
5. Numerical consistency: cycles of the quadratic family up to period 3, the passage limit, and directions near the repelling point behave as the lemmas say. This is a floating point test and no part of the proof.

A PASS line refers to the tested part only. Weak stability and non-conjugacy are established by the written proof, not by the program.

## Reproduce

`python3 -I verify.py` runs in a few seconds. It needs a Python 3 that has numpy and sympy (used here: Python 3.12.9, numpy 2.3.4, sympy 1.14.0). The saved output is `check_output.txt`. Further floating point experiments are in `src/`, with output in `runs/`. The one on the passage lemma in degree 2 also needs mpmath.

## Closest earlier results and what is new

- Dujardin, arXiv 1610.01785, Theorem 5.1: a stable family with persistent homoclinic tangencies. The saddle set there lies outside the small Julia set, so it says nothing about conjugacy on it.
- Palis 1978: the modulus log a / log b of a saddle connection. It is constant in the families here, so it does not separate the maps. The hitting time comparison at the end of the proof is of his type.
- Inou and Nakane (An implosion arising from saddle connection in 2D complex dynamics, Indiana Univ. Math. J. 68 (2019)) prove that fibre Julia sets of skew products behave discontinuously when an orbit connects two saddle fixed points, with a limit of high iterates as in parabolic implosion. Nakane (Proc. AMS 149 (2021)) continues this for super-saddle points. This is the known ingredient behind Lemmas 7 and 8. Neither text could be opened. The first statement is taken from the public summary of the research project (KAKEN 16K05213), the second from a search result. The summary says nothing about weak stability or conjugacy.
- Rigidity of conjugacies when the modulus is irrational is known for real diffeomorphisms with tangencies of invariant manifolds. The introduction of Hashimoto, Kiriki and Soma, arXiv 1710.11502, reports that Posthumus, with results of de Melo, obtains equality of the eigenvalues in that case. Theorem B of the same paper has conjugacies that are linear conformal maps on an unstable manifold. The original papers of Posthumus and de Melo were not opened.
- Berteloot and Bianchi 2018, section 10.2, question (H): asks for counterexamples to holomorphic motion of Julia sets in stable families, and gives none.
- arXiv 2405.12033: conjugacy does hold near uniformly expanding maps, and motions exist on sets of full measure. This does not conflict with the result, since the maps here have a saddle in the small Julia set.

New are the counterexample on the small Julia set itself, for all k and d, the complex version of the linear rigidity for a conjugacy that is defined only on the small Julia set (Lemmas 10 and 26), and its use at a second repelling point, which makes |mu| an invariant. Linear rigidity caused by an irrational modulus is not claimed as new in itself.

## What stays open

The question as stated is settled. Not treated: whether an open dense set of parameters in a general stable family has local conjugacies, and the analogous question for polynomial automorphisms of C^2.
