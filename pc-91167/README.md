# Constant-parameter regularized Inverse Monte Carlo converges in the gas phase (PC-91167)

**Answer: Yes.** For every admissible tuple, and in fact for every fixed $`\lambda\gt 0`$, there is $`\delta\in(0,\varepsilon]`$ such that the iteration
$`u_{k+1}=u_k+(\lambda I-F'(u_k))^{-1}(F(u_k)-F(u^\dagger))`$ started anywhere in the $`\delta`$-ball stays in the $`\varepsilon`$-ball, $`\|u_k-u^\dagger\|_{L^2}\to0`$, and $`\|F(u_k)-F(u^\dagger)\|_V\to0`$. The complete proof is in `proof.md`.

## Claims

1. **Structure of the Jacobian.** A forest bound for complex stable potentials, proved from the Kirkwood-Salsburg recursion, gives $`-F'(u)=\beta(\rho_u^{(2)}+T_u+K_u)`$ with explicit kernels, a factor $`e^{-\beta u(x)}`$ in front of $`T_u+K_u`$, and holomorphic dependence on $`u`$ (Lemmas 1, 2, 5).
2. **Weighted coercivity (known in unreviewed form, see below, proved here in a different way).** $`\langle v,-F'(u)v\rangle\ge c\int e^{-\beta u}v^2`$ for all radial $`v\in L^2`$, with one constant $`c`$ for all $`u`$ in a small ball around $`u^\dagger`$ (Lemmas 4, 5).
3. **Relative Lipschitz bound.** $`|\langle f,(F'(u)-F'(u'))g\rangle|\le C\|u-u'\|_V\,|f|_E|g|_E`$ with $`|f|_E^2=\int e^{-\beta u^\dagger}f^2`$ (Lemma 6).
4. **Convergence.** The answer Yes, for every $`\lambda\gt 0`$, on the whole window $`z\,c_\beta e^{2\beta B+1}\lt 1`$ (Theorem 1).
5. **Rate.** For some starts in every small ball (not for all starts) the $`L^2`$ error is at least $`c(\log(k+2))^{-3/(2\alpha)}`$. If in addition $`u^\dagger\le C|x|^{-\alpha}`$ for $`0\lt |x|\le r_0`$, then all starts satisfy an upper bound of the same order, and only then is the order sharp. The $`V`$-norm error does not tend to 0 if the initial error is bounded away from 0 near the origin (Theorem 2).

## Reproduce

`python3 -I verify.py` (numpy only, about 15 seconds). **The proof in `proof.md` is the certificate.** The program cannot certify the theorem. Its five PASS lines report tests of the main identities and inequalities on finite analogues (lattice gases and a closure model), not checks of the continuum statements. It uses exact lattice gases, random complex Boltzmann factors in exact arithmetic, and a radial three dimensional closure model, and it has negative controls. The saved output is `check_output.txt`.

## Relation to earlier work

- Frommer and Hanke (arXiv:2612.28304, arXiv:2607.00587, arXiv:2204.09293) have the form of the Jacobian, its injectivity on $`L^2`$, and the sectorial resolvent bound. These are linear statements. No convergence of the iteration is proved there.
- The closest earlier result is the public repository helpscott/henderson-inverse (Y. Shi, December 2026, candidate proofs awaiting review). It states a weighted variance bound (Prop. PC) that implies claim 2, and geometric convergence of a different scheme, the exact iterative Boltzmann inversion, at low density (Thm VI.2). Claim 2 is therefore public in unreviewed form and is not claimed as new. The proof here is different and self-contained.
- New here: the convergence theorem for regularized Inverse Monte Carlo in the whole window, the relative Lipschitz bounds, the invariance of the ball in the weighted norm, and the logarithmic rate.

## What stays open

Explicit values of $`\delta`$, global convergence, noisy data, and densities outside the Ruelle window.
