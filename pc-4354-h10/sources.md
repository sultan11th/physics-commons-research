# Sources opened

- arXiv:2611.26604, Scalable Simulation of Strongly Correlated Fermions with Neural Gaussian Tensor Networks, https://arxiv.org/abs/2611.26604. Main text, Appendices A, B, C.2 and D. Used: network, contraction, sampling and measurement settings, the published energy -0.7601152(107), and the statement that no configuration exceeded the delay capacity.
- Code and data of that paper, https://github.com/Chi-RZ/neural_gpeps. Used: weights and chains of `proj16x16-t0-nv4`, the per-sweep series, the activation in `state.py`. Read, not run.
- Issue #9755 of Physics Commons, https://github.com/OpenRSI-Foundation/physics-commons/issues/9755, and its public repository. Used: definition of the linear state, archived samples for the choice of the estimator, sampler and activation code. Read, not run.
- Sorella, Generalized Lanczos Algorithm for Variational Quantum Monte Carlo, https://arxiv.org/abs/cond-mat/0009149. Abstract. Used: origin of the Lanczos step in variational Monte Carlo.
- Trail, Heavy-tailed random error in quantum Monte Carlo, https://arxiv.org/abs/0909.5505. Abstract and the tail formulas of the local energy. Used: density of the local energy falls like E^-4, derived there for continuum systems and used here only as an expectation for the lattice.
- Assaraf and Caffarel, Zero-variance principle for Monte Carlo algorithms, https://arxiv.org/abs/cond-mat/9911396 (Phys. Rev. Lett. 83, 4682). Abstract and Eqs. 1 to 8. Used: the identity behind Lemma 2.
- Pathak and Wagner, A light weight regularization for wave function parameter gradients in quantum Monte Carlo, https://arxiv.org/abs/2002.01434. Abstract and introduction. Used: closest idea, a regularisation near nodes of an estimator (not of the state).
- Removing nodal and support-mismatch pathologies in Variational Monte Carlo via blurred sampling, https://arxiv.org/abs/2603.18148. Abstract. Used: closest alternative remedy for heavy tails, it acts on the sampler and not on the state.
- arXiv:2610.30321, Extreme competition between stripes and superconductivity in the hole-doped Hubbard model, https://arxiv.org/abs/2610.30321. Table S4. Used: comparison values. The value -0.7602(14) for 16x16 is an extrapolation.
- arXiv:2611.16430, Table 1, https://arxiv.org/abs/2611.16430. Used: best variational value -0.7589(19) for 16x16 at t'=0. Its -0.7604(32) is an extrapolation.
- arXiv:2612.03996, Differentiable Variational Projector Quantum Monte Carlo, https://arxiv.org/abs/2612.03996. Main text on 16x16. Its energies are projected energies.
