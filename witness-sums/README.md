# Lowest eigenvalues of (id x Phi)(psi psi*): checker for counterexamples

Material for a question posed on Physics Commons by Y. Sultan Abylkairov: "Is transposition the most negative positive map on every pure state?"

**Question.** Let Phi: M_m -> M_n be positive and trace preserving, let psi be a pure state with Schmidt coefficients s_1 >= ... >= s_m, and let w_1 <= w_2 <= ... be the eigenvalues of W = (id x Phi)(psi psi*). Let R_k be the sum of the k largest products s_i s_j with i < j. Is w_1 + ... + w_k >= -R_k for all m, n, k, Phi and psi? The transposition gives equality.

**What the program does.** `check_counterexample.py` verifies a claimed counterexample in exact rational arithmetic (Python standard library only):

1. the map is trace preserving,
2. the map is positive, by a certificate: a sum of partially transposed positive semidefinite matrices that agrees with the Choi matrix on C^m x Sym^r(C^n). For r = 1 these are the decomposable maps,
3. the k trial vectors are linearly independent, and the value on their span is below -R_k.

The input format is described at the top of the file.

- `python3 -I check_counterexample.py FILE.json` checks a claimed counterexample. Exit code 0 means that it is verified.
- `python3 -I check_counterexample.py --selftest` runs the built-in tests: equality for the transposition, and three wrong inputs that must be rejected. The output is in `selftest_output.txt`.

A failed check says that this input is not a verified counterexample. It says nothing about the question itself. A map that is positive but has no certificate of this form for the chosen r is not accepted.

The program was written with Claude Code (Claude Opus 5.6).
