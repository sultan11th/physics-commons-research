# Sums of lowest eigenvalues of (id x Phi)(psi psi*) for positive trace-preserving maps

**Question (P).** Let Phi: M_m -> M_n be positive and trace preserving, psi a unit vector in C^m x C^m with Schmidt coefficients s_1 >= ... >= s_m, and w_1 <= w_2 <= ... the eigenvalues of W = (id x Phi)(psi psi*). Let R_k be the sum of the k largest products s_i s_j (i < j) and K = m(m-1)/2. Is w_1 + ... + w_k >= -R_k always? The transposition gives equality.

**Status: partial result.** The question is settled with the exact constant for k = 1, 2, K-2, K-1, K and all m, n for every decomposable map, and more generally for every map "of contractive type". This class also contains non-decomposable maps such as the Choi maps and the Breuer-Hall maps, composed with any X -> A X A*. For m = 3 these are all k, and for m = 4 all k except 3. For k = 3 and all m >= 4 the bound holds on this class up to an explicit term of at most 0.0902 s_1^2. For general positive maps k = K-1 holds up to a small explicit term. The range 2 < k < K-2 for m >= 4 stays open.

## Claims

1. The cases k = 1 and k = K hold for all positive maps, and the reduction to s = (1,...,1,b) is valid (Propositions 4, 5, Lemma 6). These are tools and not claimed as new.
2. Operator inequality for a completely co-positive piece (Lemma 7, exact algebra), and Theorem A: for m >= 3 and every decomposable Phi, w_1 + ... + w_{K-1} >= -R_{K-1}. This is a second proof of a special case of claim 3. No other claim uses it. The transposition gives equality for every s.
3. Theorem E: let the Choi matrix be C = C' + Q with Q >= 0, C' block positive and C' <= Tr_B(C') x 1 (contractive type). Then (P) holds for k = 1, 2, K-2, K-1, K. In particular w_1 + w_2 >= -s_1(s_2 + s_3) for all m >= 3. Decomposable maps, the positive generalized Choi maps with a + b + c = 2 and 0 <= a <= 1, the positive cyclic-shift maps of Tanahashi and Tomiyama and Breuer-Hall maps are of this type. The class is not everything: Proposition I gives an explicit positive trace-preserving map on M_3 outside it. Theorem G: on this class, for every k and every 0 < t < 1, with u_i = s_i/s_1, w_1 + ... + w_k >= -s_1^2 [k t + sum_{i<j} (u_i-t)_+ (u_j-t)_+ / (1-t)]. Corollary H: for k = 3 and m >= 4 the bound -R_3 holds on this class with an extra term E(s) = s_4 (g-s_2)(g-s_3)/(g-s_4), g = min(s_1, s_2 s_3/s_4). It is at most 0.0902 s_1^2, and it vanishes for s_1 = s_2, for s_3 = s_4 and for s_4 = 0. Moreover R_3 + E <= 1 for unit vectors s, so this is never weaker than the known bound -1.
4. Theorem B: for every positive Phi the bound for k = K-1 holds with an extra term (m-2) s_{m-1}^2 delta(b), b = s_m/s_{m-1}, delta(b) = (b/2)(sqrt(b^2+8) - b - 2), and 0 <= delta <= 0.0934. The term vanishes for b = 0 and b = 1.
5. For m = 3, (P) holds for all k, all n and all maps of contractive type, and for all positive maps when n = 2. For a state on C^m x C^n whose first marginal has eigenvalues s_i^2, the k lowest eigenvalues of the partial transpose sum to at least -R_k for k = 1, 2, K-2, K-1, K. For qutrit-qubit states the negativity is at most s_1(s_2+s_3). Proposition F: for m = 3 and all positive maps, (P) follows from one inequality (E1) for two orthonormal vectors. (E1) itself is not proved in general.
6. Negative controls: six wrong inputs are detected by the checker.

## Closest earlier results

- arXiv:2508.11308, Theorem 10 (ix): for decomposable witnesses of trace one and 3 <= m <= n, the two smallest eigenvalues sum to at least -sqrt(2)/2 and the three smallest to at least -1, and both numbers are attained. They do not depend on the marginal. New here for k = 2: the bound -s_1(s_2+s_3) at every fixed marginal, attained by the transposition, and a larger class of maps. It implies -sqrt(2)/2 (the maximum of s_1(s_2+s_3) over unit vectors, at (sqrt(2)/2, 1/2, 1/2)). New here for k = 3: Corollary H, which implies -1 but is not sharp for every marginal.
- arXiv:2609.06617: the maximum over all states, for every k, of minus the sum of the k lowest eigenvalues of the partial transpose. New here: bounds at fixed marginal for k = 2, K-2, K-1, and maps other than the transposition.

The proofs are in `proof.md`. The checker tests the algebra exactly and the statements on random instances. The random tests are not part of the proof. No claim depends on the programs in `src/`.

## Reproduce

`python3 -I verify.py` in this folder (numpy and sympy, about 10 seconds, exit code 0 if all claims pass). The saved output is `check_output.txt`.

- `src/independent_test.py SEED SECONDS`: second test of Theorems A and B that shares no code with `verify.py`. Logs are `runs/independent_1.log` and `runs/independent_2.log`.
- `src/search_nondecomposable.py`, `src/search_decomposable.py`: searches for a counterexample to (P). None was found. The best ratios F_k/R_k are in `runs/search_nondec_*.log`.
- `src/frame_certificates.py SEED n SECONDS`: numerical certificates for m = 3, k = 2 and all positive maps. For all 785 random projectors tried, a certificate for the bound without the delta term was found (logs `runs/frame_*.log`). This is an observation and not a proof.
- `src/additive_lp.py`: the linear-programming experiment of Section 10 of the proof. Logs are `runs/additive_lp_*.log`.
- `src/local_search_decomposable.py`, `src/two_vector_search.py`, `src/linear_inequality_search.py`: searches for violations of (P) at middle k, of (E1), and of the inequality (LC) in Section 10 of the proof. None was found. `src/pair_certificate_sdp.py` is a numerical test which suggests that the method used for k = K-2 does not reach k = 3 directly. Logs are `runs/local_search_*.log`, `runs/two_vector.log`, `runs/linear_inequality.log`, `runs/pair_certificate_sdp.log`.

## What stays open

- 2 < k < K-2 for m >= 4, also for decomposable maps. The first open case is m = 4, k = 3 (removing the term E). The proof states an inequality (LC) that would settle all k for maps of contractive type. It is supported by numerics only.
- The exact constant for positive maps that are not of contractive type. For m = 3 this is reduced to (E1).
