# The constraint group C is the Pontryagin dual of S / sum_a S_a

**Partial result. Yes for all Pauli stabilizer Hamiltonians of the class, with a complete proof. Yes for other Hamiltonians if they obey the excitation-detector principle, which is a conjectured principle and not a theorem.**

In these cases the constraint group C = Q/pi(S) is canonically the Pontryagin dual of W_1 = S/sum_a S_a. Both groups are finite, so they are isomorphic as abelian groups.

The isomorphism sends a sector x, taken modulo planons, to a linear constraint on plane charges. Choose a translation g^N that is transverse to all planes and acts trivially on C and W_1. Then g^N x - x is a sum of planons p_a. The constraint is the total braiding of the plane charges with the periodic stack of these planons.

## Which constraint of lattice realizations is used

Only this one, called (D): a periodic stack of planon composites p detects nothing exactly when p = g^N y - y for some sector y, so that the stack is empty.

- For translation-invariant Pauli stabilizer Hamiltonians with a unique ground state in infinite space, (D) is proved. The theorem has no physical input there. Any finite qudit dimensions are allowed. Uniqueness is the exactness condition of the codes in arXiv 2412.14320, Sec. V, and not an added restriction (`proof.md`, Section 4).
- For a general gapped Hamiltonian, sectors and braiding are defined only at the physical level. There (D) is derived from the excitation-detector principle (every nontrivial detector detects something), which was proposed as a general constraint in arXiv 2506.21773. It also follows if the system made periodic along g^N is a two-dimensional anyon theory with sector group S/(g^N-1)S and nondegenerate braiding. Either one is an assumption there and is not proved here.

Theorem 1 alone is close to a restatement, because (D) encodes the duality. The real content is the derivation of (D) in Theorems 2 and 3, through Lemmas 5 and 6.

Without such a constraint the abstract statement is false. This is not a Hamiltonian with two different groups. There is an abstract planon-modular theory with C = Z_n^2 and W_1 = Z_n for every n >= 2.

## Claims

1. Theorem 1. For planon-modular data with condition (D), Hom(C, Q/Z) is isomorphic to W_1, by an explicit pairing. Also prod_a |Q_a/S_a| = |W_1|^2.
2. Theorem 2. The excitation-detector principle implies (D).
3. Theorem 3. Every planon-modular Pauli stabilizer code with a unique infinite-space ground state and no fully mobile sectors satisfies (D), so C and W_1 are isomorphic.
4. Proposition 4. For every n >= 2 there are abstract planon-modular data with C = Z_n^2 and W_1 = Z_n. They violate (D) and hence the excitation-detector principle.

All four are proved in `proof.md`, claim 2 as an implication. The program tests claims 1, 3 and 4 on examples. For claim 2 it only tests the pairing of Theorem 1 on five codes. It does not test the implication or Lemmas 5 and 6.

## How to reproduce

`python3 -I verify.py` (numpy only, about 15 seconds, one core). Output in `check_output.txt`.

- Part A starts from stabilizer matrices. It finds planons by linear algebra in a finite box, builds their loop operators, and computes the plane charges, C, W_1 and the pairing. Codes: X-cube for n = 2, 3, 4, 5, 8, 9, checkerboard for n = 2 and Chamon for n = 2. The Chamon model gives C = W_1 = Z_2^4. For n = 4, 8, 9 the planon candidates are small combinations of elementary excitations, and the groups but not the pairing are computed.
- Part B enumerates glued layer theories. With (D) the two groups always agree. The negative control is the theory of claim 4, where they must differ.

## Closest earlier results and what is new

- arXiv 2412.14320 (Wickenden, Qi, Dua, Hermele) defines C and W_1, proves that C is finite, observes the isomorphism in all its examples and says "we do not have an explanation for this phenomenon and we do not know how general it may be".
- arXiv 2610.40596 (Shirley, Wickenden, Yang, Beaudry, Hermele), Cor. 7.23, gives the self-duality of the sector module S for nondegenerate point-like theories. It does not mention C. The theorem here could also be reached from that result with a further argument on S_a and Q_a. The proof here does not use it. The abstract core is also classical: for a finite-index sublattice N of a unimodular lattice M, N*/M is the dual of M/N (gluing theory of lattices, see Lemma 2.3 of arXiv 2503.21511, after Nikulin).
- Public issue #17750 (Qingyun Qian, 2027-01-01, partial result) appeared after the proof here was finished and before it was posted. It proves the same isomorphism for sector modules $`S`$ over $`R=\mathbb Z_n[\mathbb Z^3]`$ with $`\mathrm{Ext}^2_R(S,R)\cong\overline S`$ and $`\mathrm{Ext}^3_R(S,R)=0`$. This includes exact Pauli codes with one qudit dimension whose stabilizer generators have no local relations. So for these codes, among them the setting of arXiv 2412.14320, Sec. V, that issue was public first. Its method is different (Ext duality instead of periodic planon stacks). Not contained in it are Pauli codes with relations between the generators or with mixed qudit dimensions, the derivation for general Hamiltonians from the excitation-detector principle, the explicit pairing by braiding, and the abstract counterexample. Its abstract theorem needs no braiding form, and in this respect it is not contained in the theorems here. Nothing from it is used.
- Public issues #1593 and #1620 treat untwisted shift gaugings. The formula for the weighted quotients W_l in #1620 has a magnetic summand built from the dual of a finite group C_0 = (sum_i P_i)/A. The issue notes that at l = 1 the terms divided out of it vanish. What remains is the dual of C_0. As we read it, C_0 is the electric constraint group, and this is one half of the duality for that class. The issue does not state it in these terms.
- arXiv 2506.21773 (Wickenden, Shirley, Beaudry, Hermele), Theorem 8.1, treats planon-only orders, where C = W_1 = 0.

New here: the isomorphism for all Pauli codes of the class without physical input, its explicit canonical form, its derivation from the excitation-detector principle for other Hamiltonians, and an example showing that a constraint is needed.

## What stays open

The question for Hamiltonians that are not Pauli stabilizer codes, without an assumption. This would follow from a proof of the excitation-detector principle for all gapped Hamiltonians of the class. Codes with a degenerate ground state in infinite space are outside the theorem.
