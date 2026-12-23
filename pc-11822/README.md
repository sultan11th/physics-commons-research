# Weak causality implies PSNI for charged and fermionic observable nets

**Result.** The answer to the question is yes, for both field types. On every globally hyperbolic spacetime, a weakly causal
update of the free charged scalar net (U(1)-invariant polynomials) or of the free fermionic net (parity-even part) is
past-support non-increasing. The fermionic half was already proved in public issue #4205 (Qian and Yu) under the Haag property. New here are
the charged scalar in the intrinsic matrix order and the removal of the Haag hypothesis for both fields.

**Idea.** Multiply Cauchy data by a local phase. This is a *-automorphism of the observable algebra and is
strongly causal, so a weakly causal update must produce outputs fixed by every such phase outside the causal shadow of the
input. An output is a polynomial in finitely many smeared fields. Its finite-dimensional label space is then stable under all these
phases. Smooth functions allow this only if all labels vanish there.

## Claims

1. Local phases of Cauchy data, f -> exp(i theta) f with theta smooth and compactly supported, restrict to *-automorphisms of
   the neutral algebra. They are completely positive in the intrinsic, dual and inherited orders, and in one operator order
   defined in the proof (positivity on smooth vectors). They are local to
   supp(theta) and strongly causal. (Propositions 2 and 3)
2. An element of the polynomial CCR or CAR algebra that is fixed by all local phases supported in an open set U of the
   Cauchy surface has all its labels supported off U. (Lemmas 1.2 and 1.3)
3. Weak causality implies PSNI for the U(1)-invariant net of the free charged scalar. The Haag property is not
   assumed. (Theorem A)
4. The same holds for the parity-even net of free fermions, for the polynomial net and for its norm closure, again
   without the Haag property. (Theorem B)
5. Weak causality, strong causality and PSNI are equivalent for these nets. (Theorem C, the direction from PSNI is due to Jubb)
6. The polynomial nets satisfy the Haag property that the question assumes. (Theorem D)

All six are proved in `proof.md`. `verify.py` tests their algebraic and causal ingredients in finite models with
exact rational arithmetic, with negative controls. The finite models do not replace the proofs.

## Reproduce

`python3 -I verify.py` (standard library only, under one second). It exits 0 only if every claim passes. The saved output is
`check_output.txt`.

## Closest earlier results

- Jubb, arXiv:2106.09027: the real scalar, with field kicks and the Haag property. The extension to other fields was left open.
- Public issue #4205 (Qian and Yu): the even CAR net with the Haag property. The charged scalar only for a matrix order inherited
  from the field algebra. The intrinsic case was stated as open.
- Grundling and Neeb, arXiv:1001.1010, Theorem 3.1: local CAR algebras as fixed points of local phase rotations.

New here: the charged scalar in the intrinsic order, no Haag hypothesis for either field type, a proof of that property for the
polynomial nets, and local phases as sufficient tests.

## What stays open

Operator orders on other domains, unless the local phases are completely positive for them. Von Neumann algebra closures in a given representation, bounded functions of the unbounded neutral scalar fields, and
interacting fields.
