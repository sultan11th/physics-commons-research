# Sources opened

- https://arxiv.org/abs/2502.13454 : text on Fig. 2 and Table 2. PEPS energy -0.69928(3), DMRG -0.69840 at m = 32000, extrapolated -0.70449(129),
  reference energies for 6 x 6 and 4 x 16.
- https://arxiv.org/abs/2507.02644 : Table S2. Neural state energy -0.69952 for 8 x 8 with open edges, no error bar.
- https://arxiv.org/abs/2507.01856 : Table 1 and Fig. 2. Tensor backflow -0.6955, with one Lanczos step -0.6982, extrapolated -0.6993.
- https://arxiv.org/abs/2506.08329 , https://arxiv.org/abs/2407.11779 : text search only. No 8 x 8 open-edge energy found.
- https://arxiv.org/abs/2611.26604 : text search and timing tables only. The 8 x 8 entries read there are timings.
- https://openrsi.foundation/openrsi-physics/hubbard-2d/ : parameters t = 1, U = 8 and the list of accepted results.
- https://openrsi.foundation/openrsi-physics/hubbard-2d/H11/ : target of the block, known values, no accepted results.
- https://arxiv.org/abs/2612.39653 : text on Fig. 1. fPEPS energy at D = 40 on the open 8 x 8 lattice "matches" the neural value. No digits in the text.
- https://arxiv.org/abs/2612.03996 : Eq. (1) and the results at t' = 0. Variational projector Monte Carlo, closest published method.
- https://arxiv.org/abs/2101.07045 : variational auxiliary field Monte Carlo, upper bounds at U = 8.
- https://arxiv.org/abs/2308.08594 : text search only. Optimised projector slices, cylinders and periodic lattices.
- https://github.com/LiuWenyuan-Phy/2d-hubbard-data-fpeps-PRL2025 : energies for each bond dimension behind Fig. 2 of arXiv 2502.13454.
- https://github.com/hczhai/2d-hubbard-dmrg-2024 : DMRG scripts and outputs, folder 03-8x8-N56. -0.69839706 at m = 32000, -0.70448653(128743) extrapolated.
- https://github.com/quantum-many-body-leaderboard/quantum-many-body-leaderboard : row file for this lattice. Lowest variational row -0.69952.
- https://zenodo.org/records/25645697 : description only. Certified interval [-1.008, -0.6478] for the periodic 8 x 8 lattice.
- https://arxiv.org/abs/2611.16430 : abstract and the part on the energy against projection time. Neural variational auxiliary field Monte Carlo with several
  reference determinants, periodic lattices. Closest neural relative of the method. No open 8 x 8 energy found in the text.
- https://arxiv.org/abs/2612.06824 : abstract only. Spin-projected variational auxiliary field Monte Carlo for molecules.
- https://arxiv.org/abs/2512.02666 : abstract and Fig. 8 caption, text search. Tensor networks on a Hilbert curve for the same open 8 x 8 lattice at n = 0.875,
  U = 8. The energies are only in a figure. A text search finds no value near -0.69 or -0.70.
- https://github.com/OpenRSI-Foundation/physics-commons/issues/9295 : issue text only. Partial result for block H11. Variational Monte Carlo with one Lanczos
  step, -0.68517(64), and a certified lower bound -0.954529124. Used for comparison only, no code or data taken.
