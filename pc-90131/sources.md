# Sources opened for PC-90131

Every file was saved under `dl/arxiv/` (triage), `dl/web/` (work stage) or `dl/rev_bykov/` (revision stage) and read as data only. Nothing downloaded was executed.

1. A. Sawicki, A. Borówka, K. Życzkowski, "Maximally entangled states are non-displaceable in prime-power local dimensions", arXiv:2612.09574v1 (6 Dec 2026).
   URL: https://arxiv.org/abs/2612.09574 and https://arxiv.org/html/2612.09574v1 (read in full).
   Used: Theorem 1.1 (prime powers, all U and Hamiltonian diffeomorphisms). Theorem 4.2 quotes Evans–Lekili Ex. 7.2.3 and Smith Thm 4.11 as the Floer input. HF vanishes over every field when d is not a prime power. Lemma 6.1 (maximally entangled eigenvector criterion, a criterion rather than a class). Sec. 6.1 (dressed generalized-Bell-diagonal gates, every d, and the Bell states $|B_{ab}\rangle$, used to see that the Bell-diagonal family preserves span{|jj>}). Conjecture 7.1 and 7.2. Concluding remarks: "The present invariant does not decide the non-prime-power case, where both the UBB conjecture and its stronger symplectic form remain open." No treatment of controlled gates.

2. S. Brahmachari, R. N. Rajmohan, S. A. Rather, A. Lakshminarayan, "Dual unitaries as maximizers of the distance to local product gates", arXiv:2210.13307v2, Phys. Rev. A 109, 022610 (2024).
   URL: https://arxiv.org/html/2210.13307v2 (Sec. III, IV, V.2, VI and App. C read).
   Used: the UBB conjecture for d > 2 (Sec. III.1), with the quote "it is surprising that it remains, to the best of our knowledge, unproven (or contradicted) in general for d>2". Sec. III.2 proves UBB for diagonal gates up to local dressing, every d (the closest earlier result). App. C studies block-diagonal (controlled) gates only for the distance K_D to local gates. It does not prove UBB for them. Sec. IV.1 alternating polar algorithm (triage numerics).

3. Z. Puchała, Ł. Rudnicki, K. Chabuda, M. Paraniak, K. Życzkowski, "Certainty relations, mutual entanglement and non-displacable manifolds", arXiv:1506.07709v3, Phys. Rev. A 92, 032109 (2015).
   URL: https://arxiv.org/html/1506.07709v3 (Sec. II and V read).
   Used: Sec. II, existence of states coherent with respect to two bases from the non-displaceability of the Clifford torus (an equivalent form of the phase-vector fact used in Theorem C). Sec. V, Proposition 1 (two qubits) and the conjecture for N >= 3 via non-displaceability of U(N)/U(1) in CP^{N^2-1}.

4. J. Smith, "A monotone Lagrangian casebook", arXiv:1905.04005, Algebr. Geom. Topol. 21 (2021).
   URL: https://arxiv.org/pdf/1905.04005 (text extracted, Sec. 1 and 4.3 read).
   Used: Theorem 4.10. If n is not a prime power, the Lagrangian PSU(n) in CP^{n^2-1} is narrow for every coefficient field, relative spin structure and flat line bundle. This is why Floer theory does not reach d = 6.

5. J. D. Evans, Y. Lekili, "Generating the Fukaya categories of Hamiltonian G-manifolds", arXiv:1507.05842, J. Amer. Math. Soc. 32 (2019).
   URL: https://arxiv.org/pdf/1507.05842 (text extracted, Example 7.2.3 located).
   Used: PSU(n) in CP^{n^2-1} is wide in characteristic p when n = p^k (the input behind the prime-power case).

6. S. M. Cohen, L. Yu, "All unitaries having operator Schmidt rank 2 are controlled unitaries", arXiv:1211.5201, Phys. Rev. A 87, 022329 (2013).
   URL: https://arxiv.org/abs/1211.5201 (abstract).
   Used: every unitary of operator Schmidt rank 2 can be diagonalized by local unitaries, in any dimensions. So Schmidt-rank-2 gates were already covered by source 2.

7. L. Chen, L. Yu, "Nonlocal and controlled unitary operators of Schmidt rank three", arXiv:1403.5720, Phys. Rev. A 89, 062326 (2014).
   URL: https://arxiv.org/abs/1403.5720 (abstract).
   Used: Schmidt-rank-3 bipartite unitaries are locally equivalent to controlled unitaries when d_A <= 3. With Theorem A this gives UBB for them (but only for d <= 3 in the symmetric d x d setting, where it was known already).

8. M. Idel, M. M. Wolf, "Sinkhorn normal form for unitary matrices", arXiv:1408.5728, Linear Algebra Appl. 471 (2015) 76-84.
   URL: https://arxiv.org/abs/1408.5728 (abstract).
   Used: every unitary is D1 X D2 with D1, D2 diagonal unitary and X unitary with unit row and column sums. This is the input of Theorem C.

9. D. Bykov, A. Kuzovchikov, "Isotropic embeddings of coadjoint orbits and magnetic geodesic flows", arXiv:2503.08646.
   URL: https://arxiv.org/abs/2503.08646 (abstract).
   Used: the abstract says that isotropic and Lagrangian embeddings of SU(n) coadjoint orbits (flag manifolds) into products of coadjoint orbits are known. So Lemma 5 (the frame manifold is Lagrangian in (CP^{d-1})^d) is a known ingredient. Our proof of it is self-contained.

10. K. Życzkowski, "Quantum version of the Euler's problem: a geometric perspective", arXiv:2212.03903 (2022).
    URL: https://arxiv.org/abs/2212.03903 (abstract).
    Used: checked for prior work. It concerns three copies of the maximally entangled manifold of the 36 x 36 system (AME states), not UBB for controlled gates.

11. A. Haldar, P. Agrawal, P. Deb, "Quantifying Entangling Power of Controlled Unitary Gates", arXiv:2608.21105 (2026).
    URL: https://arxiv.org/abs/2608.21105 (abstract).
    Used: checked for prior work. It concerns the entanglement that controlled gates create from inputs, not maximally entangled inputs that stay maximally entangled.

12. D. Bykov, "Haldane limits via Lagrangian embeddings", arXiv:1104.1419 (2011).
    URL: https://arxiv.org/abs/1104.1419 (abstract, work stage) and https://arxiv.org/pdf/1104.1419 (full text, opened in the revision stage, saved as `dl/rev_bykov/1104.1419.pdf`, text extracted and read as data).
    Used: Observation 2 in Sec. 6.2.1 states that the embedding of the flag manifold F_3 into (CP^2)^3, and more generally of F_N into (CP^{N-1})^N, is Lagrangian. Appendix C, just before C.2, describes F_N = U(N)/U(1)^N as the space of N ordered orthogonal lines in C^N. Appendix C.2 ("The embedding is Lagrangian") gives the dimension count dim (CP^{N-1})^N = 2 dim F_N and proves isotropy for N = 3, with the remark that the argument generalizes directly to every N. So this is an earlier source of the Lagrangian property in Lemma 5. Our proof of Lemma 5 is self-contained and covers every d. The paper concerns spin chains and sigma models, not maximally entangled states or Lagrangian intersections.

13. F. Podestà, "Homogeneous Lagrangian submanifolds of positive Euler characteristic", arXiv:0812.0162 (2008).
    URL: https://arxiv.org/abs/0812.0162 (abstract).
    Used: checked for prior work (classification of homogeneous Lagrangians of positive Euler characteristic in complex Grassmannians). It does not treat products of projective spaces or UBB.

Web searches (generic queries, no personal data) on 2026-12-18, four during the work stage plus one final search (the final one found sources 12 and 13). None found a proof of UBB for controlled gates, for gates preserving a product-diagonal subspace, or for the non-prime-power case in general. One more generic web search in the revision stage (2026-12-18T05:19Z, controlled unitaries and maximally entangled inputs and outputs in every dimension) returned only sources already listed here and unrelated papers on entangling power and maximally entangled bases.
