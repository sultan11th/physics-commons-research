# The star maximises the degeneracy of an Ising thermometer's first excited level

**Answer: the conjecture of Abiuso et al. is true for every N.** Let H = sum h_i Z_i + sum J_ij Z_i Z_j on N >= 2 spins have arbitrary real coefficients and exactly one ground state. Then the first excited level has multiplicity g_1 <= 2^(N-1) + N - 1. The star attains this value.

The proof gives more than the question asks. A whole energy window obeys the same bound, all maximisers are listed, and the low-temperature Fisher information has a sharp bound that is uniform over all H.

## Claims

Delta is the gap, E_0 the ground energy, G_N = 2^(N-1) + N - 1.

1. **Set theorem.** Take a family of cuts of an n-element set such that no partition into four nonempty parts P1, P2, P3, P4 has the cuts of P1∪P2, P1∪P3 and P2∪P3 all in the family. It has at most 2^(n-2) + n - 2 members. For n >= 3 equality holds only for the star families (all cuts that separate two fixed elements, and all cuts of single elements).
2. **The conjecture.** g_1 <= G_N for all N >= 2 and all real h, J with one ground state. The star attains it for every N.
3. **Window.** At most G_N configurations have energy in [E_1, E_0 + (4/3) Delta). The constant 4/3 is the largest possible for every N >= 3.
4. **All maximisers.** g_1 = G_N holds only for the known star and for a second star with two centres, H = (Delta/4) [ (N-3) Z_p Z_q - (Z_p+Z_q)(1 + sum of the other Z_r) ], up to spin flips and permutations. For N <= 3 the two coincide up to these operations. The two stars have the same spectrum, so they are equally good thermometers. At fixed gap there are 4 (N = 2), 24 (N = 3) and 2^N N(N+1)/2 (N >= 4) maximising Hamiltonians.
5. **Fisher information.** For T <= Delta/2 and every such H, F_T <= (Delta^2/T^4) e^(-Delta/T) [ G_N + (2^(N-1)-N)(16/9) e^(-Delta/(3T)) ]. So the largest F_T at fixed N and gap, in units of (Delta^2/T^4) e^(-Delta/T), tends to G_N as T -> 0.

All five are proved for all N in `proof.md`. The program tests them, exhaustively for small N.

## Idea of the proof

Fields become bonds to a ghost spin, and excitation energies become cut values with weights of any sign. The four-part relation of the problem statement shows that the cuts below 4/3 of the gap form a family as in claim 1. Take a smallest set U with at least two elements whose cut is in the family. Pair every cut S that splits U with S+U (symmetric difference). At most one cut of each pair is in the family, with one exception when |U| = 2. The cuts that do not split U are handled by contracting U and induction.

## Reproduce

`python3 -I verify.py` (Python 3 with numpy and mpmath, one core, under a minute). It prints one line `CLAIM k: PASS` per claim and exits with 0 only if all pass. The output is in `check_output.txt`. `src/` holds two exploratory programs (`explore.py` needs numpy and scipy, no claim depends on either), `runs/` their logs.

## Closest earlier results

- Abiuso et al., arXiv:2211.01934, Sec. III.1: the star, its multiplicity, and the conjecture. No upper bound is given there.
- The problem statement: the bound 3*2^(N-2) for all N, the exact maxima for N = 2 to 6, and the four-part relation.
- A. Deza and M. Deza (1994), Theorem 5.1: a facet of the cut polytope on n vertices contains at most 3*2^(n-3) cuts. The argument gives 3*2^(N-2) here and not the sharp value.
- Nagamochi, Nishimura and Ibaraki (1997), as quoted by Goemans (2001) and in arXiv:2609.10255: with nonnegative weights at most n(n-1)/2 cuts are below 4/3 of the minimum cut. Our claim 3 is the counterpart for weights of any sign, with the same threshold 4/3. We did not open the 1997 paper itself.
- Weakly compatible split systems (Bandelt and Dress, read in a note of Dress and in arXiv:2612.01710): the closest relative in pure mathematics. They satisfy the condition of claim 1 but are much smaller, at most n(n-1)/2 members.

Not opened, because no public copy was found: the book of Deza and Laurent, Geometry of Cuts and Metrics (Proposition 26.3.12 is cited in arXiv:math/0306049 for the facet bound), the paper of Boros and Hammer on nonnegative quadratic pseudo-Boolean functions (Math. Oper. Res. 18, 1993), and the original paper of Bandelt and Dress. By their titles and citations the first two concern inequalities valid for all cuts. A bound for all of those cannot give ours for N >= 4, see Section 8 of `proof.md`. A small risk of an overlooked statement remains.

New here: the sharp bound for all N, the set theorem with its equality cases, the window with the sharp constant 4/3, the second star, and the uniform Fisher information bound.

## What stays open

Nothing of the stated question. Not treated: Hamiltonians with several ground states or with terms on three or more spins (the bound fails for both, see Section 7 of `proof.md`), and the best bound for wider windows.
