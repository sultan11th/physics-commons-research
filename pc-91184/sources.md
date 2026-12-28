# Sources opened

- https://github.com/DelicateNorman/monostable-tetrahedra/tree/4b96eda114094cf0c48b9d723960d49b68ffc531 (proof.md, near.json, log.md). Took the
  conventions, the two arrow patterns, the simplex integration formula, the exclusion of the end-root pattern for R up to 1216, and the lower
  bound B(1000) > 0.00049336.
- https://arxiv.org/abs/2612.06550 (Section 1.3). It asks for the minimal density ratio of a monostable simplex. It does not ask about tolerance.
- https://arxiv.org/abs/2304.06984 (Section 2, Theorem 1). A tetrahedron can be loaded to be monostable exactly when it has an obtuse path.
- https://arxiv.org/abs/2506.19244 (abstract, Section 4). Frame model and the two falling patterns.
- https://arxiv.org/abs/2612.20133 (Definition 2.4, Theorem 2.5). The least density ratio for a prescribed centre is reached by a binary density
  cut by a plane.
- https://arxiv.org/abs/1301.4031 (abstract and introduction). Internal robustness, where the centre moves and the body is fixed.
- https://github.com/Tessera868/monostable-tetrahedron-density-contrast (README, ROBUST_CONSTRUCTION_REPORT.md, parts of
  LOWER_BOUND_6068_REPORT.md and TYPE_II_DENSITY_INFIMUM.md, first public 2026-12-24). An exact design at ratio 1000 with certified centroid
  radius 0.00049336 D, without a claim of optimality. A universal density bound 606.8 at zero radius. The exact infimum 3446.82 for the chain pattern.
- https://arxiv.org/abs/2612.20133 (Section 4, Theorem 4.1 and Corollaries 4.2 to 4.5). Convexity of the least density ratio as a function of the
  centre, and its minimum over a loading zone. No ball of allowed centres is treated.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/10659 (the proposal and its one automatic comment). The exact statement of the question and
  the lower bound B(1000) > 0.00049336.

The files robust_geometry_1000.json and robust_1000.json of the Tessera868 repository (commit 275537a317, folder x_Tessera_Monostable_Tetrahedron_Robust_Designs)
were read again after the review. Our evaluation of this design with exact rational tests gives the tolerance 0.00049336069770094 D.

Search at the end of the work (27 December 2026): public issues on this problem (none), papers that cite arXiv 2304.06984 (five, none on this question),
new commits in the two repositories above (none after the versions read), and web searches for the exact claim, for a doctoral thesis, for personal pages and
Zenodo records, and for a general theorem on centroids under two-sided density bounds. No upper bound on B(1000) was found. The lists of papers that cite arXiv
2612.06550 and 2506.19244 could not be loaded at the end. An earlier pass had loaded them (none and three citing papers) and found nothing on this question.
