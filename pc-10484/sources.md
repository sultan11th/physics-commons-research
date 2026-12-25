# Sources opened

One entry per source. "Abstract only" and "keyword search" say how much was read.

## The conjecture and its background

- arXiv:2508.04777, https://arxiv.org/abs/2508.04777 (Absolutely maximally entangled pure states of multipartite quantum systems). Section III.1 and Appendix C.2. Quote: "It is conjectured that this state provides maximal geometric entanglement among all states of the four-qutrit system".
- arXiv:2210.13475, https://arxiv.org/abs/2210.13475 (Finding maximal quantum resources). Section VII reports that the numerical search for four qutrits converges to a geometric measure of about 8/9 and identifies the AME(4,3) state. It gives 23/24 for four ququads. Appendix I gives general bounds.
- arXiv:2506.15609, https://arxiv.org/abs/2506.15609 (chiral symmetries). Quote: "For four qutrits the largest possible value is" 8/9. It also gives a four-qutrit chiral state with 7/8. A search for 1/12 and 11/12 gave no hit.
- arXiv:2512.02749, https://arxiv.org/abs/2512.02749 (Minimal decomposition entropy). Section IV.2 and Table 2. No new state above the previously known maxima in random ensembles.
- Data repository of arXiv:2512.02749, https://github.com/Izwez/minimal-decomposition-entropy, file ensemble-maximum/state_N_4_d_3.npy. Its largest squared product overlap was computed here as 0.1715, so it is not a counterexample.
- arXiv:1710.02267, https://arxiv.org/abs/1710.02267 (How entangled can a multi-party system possibly be?). Eq. (18) and (19), Example 6 and Table 2. The best value listed for four qutrits is the distance 1.1547, which is overlap 1/9. The general bound gives overlap at least 1/27.

## Closest earlier results

- arXiv:1002.2511, https://arxiv.org/abs/1002.2511 (Zhu, Chen, Hayashi, additivity of entanglement measures). Sections 4.1, 4.3, 4.4 and 5.1. Prop. 21 gives the geometric measure log(d(d-1)) of the antisymmetric Werner state. Prop. 23 bounds the two-copy measure of real states. The four-qutrit state used here and the values 1/12 and 11/12 were not found.
- Zenodo record 25265415, https://zenodo.org/records/25265415 (LOCC cut-cone thresholds, 16 Dec 2026). Description and extracted PDF text around Eq. (4). It defines the same four-party vector for every d, with squared norm 2(1-1/d) and rank d(d-1)/2. No product overlap was found in it.
- arXiv:1803.09788, https://arxiv.org/abs/1803.09788 (Highly entangled tensors). Section 1.1, Theorem 1.5: an upper bound for the least squared spectral norm of unit tensors. For n = 3 and k = 4 its smallest value over the free parameter is about 0.538 (our evaluation), so it does not reach 1/9 or 1/12.
- arXiv:1707.02569, https://arxiv.org/abs/1707.02569 (best rank-one approximation ratio). Sections 2, 4.2 and 5.3. No 3x3x3x3 value in the parts read.

## Four-qubit states (used for the remark at d = 2)

- arXiv:quant-ph/0005013, https://arxiv.org/abs/quant-ph/0005013 (Higuchi, Sudbery, How entangled can two couples get?). Section 3, definition of the four-qubit state M4 used in Claim 2.
- arXiv:2608.21185, https://arxiv.org/abs/2608.21185 (The Entanglement Content of Quantum Measurement Bases). Abstract, and the section on maximal entanglement and local discrimination, Eq. (66) and the text after it. It gives the squared overlap 2/9 for M4. A keyword search found no four-qutrit value.
- arXiv:quant-ph/0407135, https://arxiv.org/abs/quant-ph/0407135 (Complete hierarchies of efficient approximations to problems in entanglement theory). Section IV.2. It treats another one-parameter family of four-qubit states numerically. No qutrit value.
- arXiv:2212.11690, https://arxiv.org/abs/2212.11690 (geometric measure for four-qubit systems). Keyword search for the Higuchi-Sudbery state only.

## Opened and found not to bear on the result

- arXiv:2611.05757, https://arxiv.org/abs/2611.05757 (four and seven qubits). Abstract and headings. It treats entropies of qubit states.
- arXiv:2503.23247, https://arxiv.org/abs/2503.23247 (non-multiplicativity of the geometric measure). Abstract and keyword search. It treats mixed states near the antisymmetric projector. No hit for 1/12, 11/12 or 8/9.
- arXiv:2601.23243, https://arxiv.org/abs/2601.23243 (hierarchies for the geometric measure). Abstract and one keyword search. No four-qutrit result seen.
- arXiv:1705.07160, https://arxiv.org/abs/1705.07160 (theoretical and computational aspects of entanglement). Abstract and keyword searches. No four-qutrit result seen.
- arXiv:2601.19677, https://arxiv.org/abs/2601.19677 (transversal gates and the AME(4,3) state). Abstract only. It concerns local symmetries.
- arXiv:1506.04788, https://arxiv.org/abs/1506.04788 (minimal decomposition entropy). Abstract and keyword search. No four-qutrit result seen.
- arXiv:2508.04310, https://arxiv.org/abs/2508.04310 (parity of permutations). Table 1 and Supplement III. No four-qutrit value above 8/9.
- arXiv:1805.00364, https://arxiv.org/abs/1805.00364 (Young diagram subspaces). Theorem 1. It bounds one-party Schmidt coefficients.
- Enriquez, Wintrowicz, Zyczkowski, Maximally Entangled Multipartite States: A Brief Survey, J. Phys. Conf. Ser. 698 (2016) 012003, https://doi.org/10.1088/1742-6596/698/1/012003. Table 1 and Section 5.6. For four qutrits it lists only the AME state (log 9 for all q) and the symmetric state D[4,(2,1,1,0)] (log 12 for q = 1 and 2, log(16/3) in the last column). Neither is the state used here.
- Zenodo records 24612507 and 24627728. Abstracts only. They treat AME(4,3) for other questions.

## Searches without a relevant hit

- Zenodo API, two queries (geometric entanglement with qutrit, four qutrits), newest first, titles of up to 15 hits each read.
- Web searches: four-qutrit counterexample to 8/9, minimal spectral norm of 3x3x3x3 tensors, github.io and Zenodo pages, invariant states of identity and swap type, one-parameter families through the Higuchi-Sudbery state. No source with a four-qutrit value above 8/9.
