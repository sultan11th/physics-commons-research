# Sources opened

- Proposal text and its pinned note, https://github.com/DelicateNorman/critical-bundle-lifetime/blob/9c644f82536e9c40ed26e667aa6a1c6493e92fe7/proof.md (sections on discretization, the diagonal limit and the literature). It gives the limit law of T_n / n^(1/3) and the tail of the limit variable. It says the full range is not proved.
- Exact table in the same repository, pmf.json. Used to test our finite-n identity for n = 2, 3, 5, 8, 10.
- C. Roy, S. Kundu, S. S. Manna, https://arxiv.org/abs/1306.4817 (abstract, and lines found by a word search). Numerical support for the exponent 1/3 of the mean relaxation time. No tail law seen in the parts read.
- S. Roy, S. Biswas, P. Ray, https://link.aps.org/doi/10.1103/PhysRevResearch.1.033047 (read only in part: page opened, log-normal passages found by a word search). Numerical log-normal fits of failure times.

## Added by the prior-work search (2026-12-30)

- A. Nachmias, Y. Peres, Critical random graphs: diameter and mixing time, https://arxiv.org/abs/math/0701316 (introduction, Proposition 1.4, statement read in the paper's text). For the complete graph and p <= (1 + lambda n^(-1/3))/n there is c = c(lambda) > 0 such that P(some component has diameter > A n^(1/3)) <= exp(-c A^(3/2)). The same bound is stated for random regular graphs. The value of c is not given. Used for comparison only, not in the proof.
- https://arxiv.org/abs/2006.06838 (introduction and Section 6, by word search). Height profiles of near-critical random graphs and Brownian motion with parabolic drift. No duration tail seen.
- https://arxiv.org/abs/1505.02804 (Section 2, Theorem 3). Bound O(n^(3/4+eps)) on stripping rounds inside the critical window. Part I, https://arxiv.org/abs/1501.02695 (abstract and headings only).
- https://arxiv.org/abs/1012.3535 (Section 4.1). Conjecture on the number of generations of the first supercritical bootstrap percolation process.
- https://arxiv.org/abs/2504.06862 (main text, by word search). Heuristic N^(1/3) plateau time in interdependent networks.
- https://arxiv.org/abs/2611.28811 and https://arxiv.org/abs/2608.20555 (abstracts, headings, word search). Large deviations and critical scaling of cascade size in the Granovetter model. No duration law seen.
- https://arxiv.org/abs/1606.06062 and https://arxiv.org/abs/2310.05658 (abstracts and word search). Numerical failure times and avalanche shapes in fiber bundles.

## Final search (2026-12-30)

- Commit list of the proposers' repository, https://api.github.com/repos/DelicateNorman/critical-bundle-lifetime/commits. Still one commit.
- Citing papers of math/0701316 (113 titles filtered by words on duration, rounds, lifetime, tail, bundle). None on this question.
- Five web searches (lifetime tail of the bundle, theses on critical cascade duration, personal pages and Zenodo, papers citing 1306.4817, general tail theorems for critical branching with parabolic drift). Only result lists were read. None shows the law proved here.
- Standard facts used without a separate source: Doob's inequality, Donsker's theorem, Girsanov's theorem, the ergodic theorem for one dimensional diffusions, the Dvoretzky-Kiefer-Wolfowitz inequality with Massart's constant, Stirling's bounds.
