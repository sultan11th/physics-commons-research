# Normal linear stability of the planar interface in Active Model B+

**Result.** For every finite $`\lambda,\zeta`$ the interface is linearly stable to changes of its profile across its thickness. The linear operator
$`L=\partial_x^2[f''(\phi_0)-K\partial_x^2+2\nu\phi_0'\partial_x]`$, $`\nu=\lambda-\zeta/2`$, has spectrum exactly $`(-\infty,0]`$ in $`L^2(\mathbb R)`$. It has no
eigenvalue, real or complex, off the closed negative half-line. Localized perturbations with zero integral do not grow algebraically either. For
$`t\ge1`$ they decay at least like $`t^{-1/2}`$ in $`L^p`$ for all $`2\le p\le\infty`$. For $`t\le1`$ they stay bounded in $`L^2`$. This includes all parameters at which height ripples along the interface are unstable.

## Claims
1. A stationary planar profile exists for every $`\nu`$. It is unique up to translation and reflection, strictly monotone, and $`f''\gt 0`$ in both bulk phases.
2. With $`g=\phi_0'`$ and $`w=e^{-2\nu\phi_0/K}`$ the inner operator is $`Au=-(K/(wg))(wg^2(u/g)')'`$. The eigenvalue problem becomes
   $`a_1(a_2(a_3m'')')'=-\sigma m`$ with positive $`a_1,a_2,a_3`$.
3. On a finite interval with $`m=m'=0`$ at both ends every eigenvalue $`\sigma`$ is real and negative. (Not claimed as new. A short full proof is included.)
4. On the whole line the spectrum of $`L`$ is exactly $`(-\infty,0]`$ for every finite $`\lambda,\zeta`$.
5. If $`(1+|x|)u_0\in L^1`$ and $`u_0\in L^2`$, then $`e^{tL}u_0=c\phi_0'+O(t^{-1/2})`$ for $`t\ge1`$ in $`L^p`$, $`2\le p\le\infty`$, with $`c=\int u_0/(\phi_+-\phi_-)`$. For zero integral $`c=0`$.

All five are proved in `proof.md`. `verify.py` tests each one numerically or symbolically, with negative controls. The tests cover sample parameters only. For claim 4 this
is the region $`0.001\lt |\sigma|\lt 60`$, $`|\arg\sigma|\lt 0.96\pi`$ at finitely many $`\nu`$. They illustrate the theorem and are not part of the proof. The printed eigenvalues are
approximate grid values, not bounds.

## How to reproduce
`python3 -I verify.py` (numpy, scipy, sympy, about 40 s on one core). The saved output is `check_output.txt`.
`python3 -I src/random_nu.py verify.py 1` repeats the Evans-function count at five random values of $`\nu`$ (logs in `runs/`).

## Relation to earlier work
The closest earlier result is arXiv 2103.15563, Appendix D. It has the analytic statement for $`\zeta=2\lambda`$, where the operator is self-adjoint, and numerical spectra
otherwise. arXiv 2412.02854, Sec. II.4, states that showing stability analytically for AMB+ "remains an open problem". For real eigenvalues the
finite-interval lemma is contained in results recalled by Elias and Pinkus 2002, Section 1 (credited there to Krein, Karlin and Karon). That section covers real eigenvalues only.
The exclusion of non-real ones belongs to oscillation-kernel theory, whose original sources were not consulted, and is proved here in full. Howard (Commun. Math. Phys. 269, 2007)
assumes spectral stability for a class of equations without the squared-gradient term, and verifies it in the self-adjoint tanh case. New here are the factorization that makes the finite-interval lemma applicable to AMB+, the passage to the whole line, and the
analysis at the edge $`\sigma=0`$ for $`\nu\neq0`$.

## What stays open
Nonlinear stability, noise, perturbations that vary along the interface, and perturbations that are not localized.
