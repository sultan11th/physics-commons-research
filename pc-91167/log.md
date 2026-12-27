# Log (UTC)

- 2026-12-27 12:20 Read the problem statement. No earlier result on this problem was found in the public issue search.
- 2026-12-27 12:25 Exact lattice-gas test finished. The form bound of the Jacobian against the pair distribution holds with a constant that does not degrade in the core. The L2 error decreases. The weighted sup norm can grow by a factor of 3.8, so a contraction argument in that norm is a dead end.
- 2026-12-27 12:25 Second lattice test finished. The relative Lipschitz constant of the Jacobian stays between 1.0 and 1.13 for all core heights and ring sizes tried.
- 2026-12-27 12:26 Checked injectivity of the Jacobian on L2. Left open in 2204.09293, proved in 2607.00587.
- 2026-12-27 12:27 Wrote the plan for a proof of the answer Yes. The difference estimates for the correlation functions are still to be proved.
- 2026-12-27 12:42 Prior-work search finished. No proof of the main statement was found. A public repository of December 2026 already has the weighted coercivity of the Hessian and a low-density convergence proof for the iterative Boltzmann inversion. The low-density fallback is dropped as a goal of its own.
- 2026-12-27 12:48 Found a complete argument on paper. Forest bound for complex potentials, a direct variance lower bound by hidden cells, an implicit Euler energy estimate, then weighted sup norm. Writing the checks next.
- 2026-12-27 12:57 One test of the hidden-cell step failed at first. The cause was the test program, which let isolated cells see the other good cells. After the correction all checks pass.
- 2026-12-27 12:57 Wrote the full proof and attacked it. One gap found and closed: the class gives no upper bound for the reference potential inside the radius r0, so the limits are now taken on level sets of the Boltzmann factor.
- 2026-12-27 12:57 Repeated the public issue search, the web searches and the check of the closest repository (no new commit). No convergence theorem for this iteration was found. The citing list for 2204.09293 could not be loaded in this repeat, so a title search on the web was used instead.
- 2026-12-27 13:11 A reviewer report was received. It found no fatal problem and eight minor ones. Public issues checked again, none names this problem and no new comment was posted.
- 2026-12-27 13:11 Uniformity in the potential is now stated and justified in Lemma 4, (3.5) and (4.3), and named where Proposition 9 uses it.
- 2026-12-27 13:11 Lemma 2 is written in full: skeleton, branch factors, chains, list of reduced forests, integration over branch points. The checker now tests formula (1.1) with branch points and marked inner points, in exact arithmetic up to seven integrated points.
- 2026-12-27 13:11 Added a paragraph on thermodynamic limits with an estimate of the boundary terms.
- 2026-12-27 13:11 Compared the rank one term with the literature. The derivation in 2612.28304 and the formula in 2204.09293 agree with ours, the displayed formula (10) does not. Added a remark.
- 2026-12-27 13:11 Shortened the title, since the logarithmic order is sharp only under an extra core bound. Corrected a wrong lemma number in the checker. The checker now says in its output that it tests finite analogues only. Reran it, all claims pass.
