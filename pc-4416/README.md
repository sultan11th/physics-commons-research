# PC-4416: the boost count for spin-3/2 SU(2)_k anyonic chains is two for every k >= 8

**Answer: NO.** With g = pi/(k+2) and h = al P_1 + be P_2 + ga P_3, the nonzero couplings (real or complex) with [Q_2,Q_3] = 0 for all large even L are

- for every k >= 8 exactly two points: TL = [1:1:1] and FZ = [cot g : cot g+cot 2g : cot g+cot 2g+cot 3g],
- for k = 7 exactly three points: these two and [4(1+cos(pi/9)+cos(2pi/9)) : 5+4cos(pi/9) : 1].

Scope: Q_3 has zero extra local term, as the question states. An extra two-site term in the span of P_1, P_2, P_3 adds no solution (`proof.md`, Proposition 5).
Other extra terms are not treated.

So "exactly three isolated points for each k >= 7" holds at k = 7 only. Commutation at one even length L >= 2k+9 already implies it at all even L >= 4.

## Claims

1. For every k >= 8 there are at most two solutions, TL and one further point. (Proof, with exact identities over Q(t), t = 2cos g, and exact root counts.)
2. TL and FZ are solutions for every k >= 8. (Exact substitution over Q(t).)
3. For k = 7 the solutions are exactly TL, FZ and the third point, which has the couplings of the U_q(G2) R-matrix at q = exp(i pi/18). (Exact, cubic field.)
4. The statement in the question is false, first at k = 8. (Follows from claims 1 to 3 and the reduction.)
5. Projection lemma of the reduction. (Proved in `proof.md`, Section 4. The program tests it numerically at k = 7, 8, 9.)
6. Periodic chains give the same counts for L = 4 at k = 7, 8, 9, 10, 12, 20 and for L = 6 at k = 7, 8, 9, 10. (Numerical test with projectors built from Jones-Wenzl projectors, no 6j symbols.)

The reduction from the chain to three sites is proved in `proof.md`, Sections 3 and 4.

## Reproduce

`python3 -I verify.py` (a few seconds, output in `check_output.txt`). `python3 -I verify.py --long` adds L = 8 at k = 7, 8 (output in `runs/verify_long.txt`).

## Closest earlier result and what stays open

Bytsko, arXiv:math/0412482, Prop. 6: exactly two regular U_q(sl2)-invariant R-matrices of spin 3/2 when q is not a root of unity. New here are all roots of unity
k >= 7 without exceptions, the commutator condition on the constrained periodic chain, and completeness at k = 7. The solutions themselves were known.

arXiv:2605.28946 says: "k >= 7 is generic and we find three isolated integrable points, which we also verify numerically for k=8,9." It prints no couplings for these levels.
The theorem excludes a third point there, and direct periodic chains give two. We do not know where the reported third point came from. An extra local term in the span of the projectors
cannot produce it. The footnote of the paper names psu(2)_8, which has no object equivalent to spin 3/2, so its setting is unclear. Details, and label slips in the printed couplings
at k = 6 and 7, are in `proof.md`, Section 7. Nothing in the question as stated stays open.
