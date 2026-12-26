# Driven Markovian emitters in a Mach-Zehnder interferometer: when can the QFI beat linear growth?

Two identical driven emitters with one jump operator L feed the two ports. QFI is the quantum Fisher information for the angle at 0, T is the emission time.
The question is about the light after both emitters are projected on a final state with success probability at least p0. We call this the projected QFI. The joint QFI is the one of
the pure state of emitters and light with the emitters kept. The projected QFI is at most the joint QFI divided by p0. Full statements and proofs are in `proof.md`.

**Status: partial result.** The case singled out in the question (L proportional to |g><e| with any number of non-radiating levels) is settled completely: the QFI
is at most linear for every drive. The general question is settled for at most three levels and for several classes in every dimension. A general criterion for
four or more levels stays open.

Block condition (N): L has two orthogonal invariant subspaces V1, V2 and there are z1, z2 in the numerical ranges of L on V1 and V2 with Im(z1 conj(z2)) not 0.

## Claims

1. If L has rank one, in particular L = sqrt(gamma)|g><e| with any number of non-radiating levels, then QFI <= 8(9+8 sqrt 2) n <= 163 n for every H(t), every T,
   every initial state and every final projection. Here n is the mean photon number of one emitter.
2. If (N) holds, the projected QFI reaches c T^2 for every p0 below a constant p*(L) > 0. If (N) fails there is eta(L) > 0 such that the joint QFI is at most C T^(2-eta) and the projected QFI
   at most C T^(2-eta)/p0, for every drive and every p0 > 0. So T^2 growth for some p0 > 0 is equivalent to (N).
3. Superlinear growth without (N) exists. For every k >= 2 there is an L on 2k levels where (N) fails and
   - without projection the joint QFI reaches (4/pi^2)(512 T)^(-1/k) T^2 for all T >= max(22, 4^k/512),
   - with projection the QFI reaches (4/pi^2)(2^15 T)^(-1/k) T^2 for T >= T_k, with success probability of each emitter at least 0.4. T_k is not explicit.

   The first case is T^(3/2) on four levels. The bounds are asymptotic. For k = 2 and T = 22 the first bound is 1.8, below the trivial part 8n of the QFI, and it passes 8n only for T above about 5*10^4.
   The QFI itself is much larger at moderate T. For k = 2, computed directly, QFI/T is 30.1, 57.5, 112.6, 222.8 at T = 125, 500, 2000, 8000 (8n/T is about 4) when eps^4 T = 1/10, with the same
   values up to 0.1 percent after projection. With the choice eps^4 T = 1/512 of the proof it is 7.9, 11.9, 19.8, 35.6. A table with k = 3 is in Section 3 of `proof.md`.
4. The QFI is at most linear, with or without projection, if L is a phase times a Hermitian operator, or if L has no two orthogonal invariant subspaces.
   A final projection with success probability p raises the QFI at most by the factor 1/p.
5. For at most three levels superlinear growth of the projected QFI for some p0 > 0 is possible if and only if (N) holds.
6. One non-radiating level and an invertible radiating block M on n levels without two orthogonal eigenvectors: the joint QFI is at most C T^max(1, 2-2/(n-1)) and the projected QFI at most
   this divided by p0, for every drive. For n >= 4 and M outside a null set a pulsed drive reaches c (T/log T)^(2-2/(n-1)), also with projection on a pure final state. The pair then succeeds with
   probability tending to 1/4. So for one non-radiating level and M outside a null set the growth exponents of the projected QFI are
   1, 1, 4/3, 3/2, 8/5, ... for n = 2, 3, 4, 5, 6, ..., up to a logarithm.

## Reproduce

`python3 -I verify.py` prints one line per claim. The saved output is `check_output.txt`. It needs a Python 3 interpreter that has numpy, scipy and sympy. The standard library alone is not enough.
Tested with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0. It takes one to two minutes on one core. `python3 -I verify.py 3 6` runs only claims 3 and 6.

What the program shows and what it does not show. The algebra of the examples in claims 3 and 6 and the eigenline statement in claim 5 are checked in exact Gaussian rational arithmetic.
Everything else is a floating point test of the proved statements on instances, with negative controls. PASS in claims 1, 2, 4, 5 and 6 means that these tests agree with the statement.
The upper bounds rest on the written proofs alone.
For claim 1 the constant 162.51 is not sharp. The largest QFI/n found in a search over drives is 17.6 (`runs/rank_one_search.txt`), so a test of the final inequality cannot detect a moderate error in the constant.
The program therefore also tests the steps that produce the constant: the identity for Q2 with its factor 8, the energy balance, and each intermediate integral against its bound. The identities hold to 1e-6 or better.
The intermediate integrals stay far below their bounds, so these tests do not prove the constant either. For claim 5 the program also optimises periodic two-segment drives. This is a search, so it supports the linear law and proves nothing.
For claim 6 it computes the projected QFI of the pulsed drive and its success probability directly. The numbers are consistent with the exponent. The ratio to (T/log T)^(2-2/(n-1)) still falls slowly in the computed range.

`src/` holds the exploratory programs and `runs/` their output.

## What stays open

For four or more levels: a criterion that separates linear from superlinear growth when (N) fails, L has two orthogonal invariant subspaces, rank at least two and is not a
phase times a Hermitian operator. In particular the growth exponent for a radiating block of rank at least two with two or more non-radiating levels is open.
In claim 6 it is open whether the logarithm can be removed. The constants in the upper bounds of claims 2, 4, 5 and 6 come from compactness (in claim 2 also from the Lojasiewicz inequality) and are not explicit, except in the Hermitian case of claim 4.

## Closest earlier work

arXiv:2504.05111 gives the QFI formula, the linear bound for contractive dynamics, examples with quadratic growth and numerical evidence for the |g><e| case. It calls a
rigorous treatment of the level structure an open question. arXiv:2602.16067 characterises the jump operators whose dynamics contracts for every bounded drive (the second half of claim 4 follows
from it for bounded drives). An emitter |g><e| with a non-radiating level is not in that class. New here are claims 1, 3, 5 and 6, the equivalence and the gap in claim 2, and the short treatment of projections.
