# Log

- 2026-12-30 22:00 UTC. Read the problem, the proposal and its thread. No earlier issue on this problem.
- 2026-12-30 22:01 UTC. Opened the sources. 100 random-start minimisations all reach the coherent value.
- 2026-12-30 22:01 UTC. Dead end: dephasing about the Husimi axis alone does not separate the values.
- 2026-12-30 22:02 UTC. Fixed sign regions give quadratic lower bounds on large balls of states. Started a branch and bound prototype.
- 2026-12-30 22:03 UTC. Floating-point prototype closes from the full box down to |u| = 0.07.
- 2026-12-30 22:05 UTC. It also closes down to |u| = 0.03. The run to 0.015 hit its time limit. A crude local bound holds numerically near 0.002.
- 2026-12-30 22:07 UTC. Sampled the cost of the inner shells. Estimates are 2e6 to 2e7 nodes per shell.
- 2026-12-30 22:07 UTC. Decision: attempt a computer-assisted proof.
- 2026-12-30 22:16 UTC. Prior-work search. Papers, citing papers, public issues, two theses, GitHub and Zenodo were searched. No global proof at spin 3 was found. Closest: Blore, Theorem B (local). Numerical evidence at spin 3 is already in Davis et al., Sec. V.3.
- 2026-12-30 22:22 UTC. Dead end: a Frank-Wolfe solver for the best region of a box zigzags and gives poor bounds.
- 2026-12-30 22:26 UTC. A projected Newton solver with the exact band-shift Hessian works. Regions adapted to the worst mixture in a box cut the number of nodes from millions to hundreds per shell.
- 2026-12-30 22:29 UTC. After a fix of the splitting rule the search closes for constant 0 (3183 nodes) and constant 3/20 (73373 nodes).
- 2026-12-30 22:32 UTC. Wrote the checker. First runs failed: wrong table offset, wrong congruence matrix, and a root grid different from the search. All three were fixed in the checker.
- 2026-12-30 22:36 UTC. Both certificates and the local lemma pass with rigorous error bounds.
- 2026-12-30 22:39 UTC. Added an upper bound for the constant, direct quadrature tests, sampled leaves and six negative controls. Independent random-state tests agree with the theorem.
- 2026-12-30 22:40 UTC. Repeated the prior-work search (public issues, citing papers, F18 issues, GitHub, Zenodo, web, theses). No global result at spin 3 found. Certificates rebuilt from the source are identical.
- 2026-12-30 22:43 UTC. Self-review of bounds, printed digits and lemma ranges. The box bound was tested on 3000 random indefinite forms without a violation. Final public issue search: no other answer. Deliverables complete.
- 2026-12-30 23:03 UTC. Revision after an independent report, which found no error in the proof or the program and listed six minor points. (1) The credit to Blore now separates the conditional Theorem B from the certified list of 29 spins, checked again in the source files. (2) A stale comment in the checker is corrected. (3) Claims 3 and 4 now test positivity of the certified bounds and print the measured minimum, rounded down. (4) The checker also tests that the sides of the nested boxes are dyadic, and a perturbed file is rejected. (5) The interval for the coherent value is printed with one digit fewer. (6) The random-state files are labelled as illustrations. All claims pass. No other answer in the public issue search.
