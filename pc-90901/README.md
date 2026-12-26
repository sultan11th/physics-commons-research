# PC-90901: full answer to the main task (a translation-invariant local bath with entropy production O(1/n^2)), special case k = 1 open

**Main task: yes.** The special case k = 1, which the statement lists as also open, is not addressed. With D = 2, r = 1, k = 64 qubits per site, beta = 1 and one fixed diagonal nearest-neighbour term h (norm at most 856, this is the constant J of the problem), the max-cooling permutation on the L x L torus, L odd, n = 64 L^2, gives

- q_n <= (1/2) n^-3 for every odd L >= 17 (in fact exponentially small in L^2),
- limsup n^2 Sigma_n <= C* < 3500.

So Sigma_n <= C/n^2 along L_m = 2m + 15 with a finite constant C, and C = 3500 works for all sufficiently large m. It is not claimed for all m. By Reeb and Wolf the order 1/n^2 is optimal.

**Bath.** Each site has 20 copies of (two Ising spins, one ancilla) and 4 free qubits with gaps 1, 2^(1/4), 2^(1/2), 2^(3/4). Each Ising layer is antiferromagnetic along x and ferromagnetic along y, with bond cost 10 (called J in the proof). On an odd torus each layer must hold one domain wall along y. The ancilla has the same partition function but a different mean energy for the two signs of the spin product. So the bath energy is linear in the relative wall position, which is uniform.

## Claims

1. Bath data: exact equality of the ancilla partition sums, norm bound, q_n <= (1/2) n^-3 for odd L >= 17.
2. Protocol: rank formula for Sigma_n and value of q_n.
3. One layer: forced wall on odd tori, exact band of the transfer matrix, selection rule.
4. One copy: its characteristic function is at most C/(L|1-r|) + C L^(-1/3) (ln L)^(1/2). The program checks the expansion constants, the wall position formula, the two-speed lemma and finite-size instances. The bound itself is proved in Sections 4 to 8 of proof.md.
5. Constant: C* < 3500, with an exact rational bound for the Fisher information. The limit statement is proved in Sections 3 and 9.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, about one minute on one core). Output: `check_output.txt`. Optional arguments select claims, for example `python3 -I verify.py 1 5`.

Checked by program: exact data, finite-size identities, constants. Proved on paper only: the asymptotic statements. The values n^2 Sigma = 3250 to 3467 for L = 17 to 61 in claim 5 are floating-point numerics in a model with straight walls. They are an illustration and not part of the proof. At bond cost 10 walls bend only at sizes L of order e^10 and beyond, so these values test the straight-wall regime only.

## What stays open

- k = 1 (one qubit per site), and the smallest possible k.
- The best constant for local baths. An explicit size from which C = 3500 holds.
- Even L is not covered by this construction. The question asks for one infinite sequence.

Files: `proof.md` (full proof), `verify.py`, `check_output.txt`, `sources.md`, `log.md`, `src/` (exploration scripts).
