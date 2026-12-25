# No positive graviton normalization in the zero-subtraction supergluon bootstrap

**Answer: no.** The question is whether real smearing weights on `0 <= p <= M` can turn the zero-subtraction kernels of arXiv:2606.09980 (Eqs. (67), (72), (94) to (96)) into a finite positive semidefinite kernel normalized by `G` alone. They cannot. Two independent arguments are given.

1. **Rigidity.** In the kernel class named in the problem, the only positive semidefinite smeared kernel is `K = 0`. No condition on the `g0` coefficients is needed, so mixed normalizations such as Eq. (74) of the source are excluded too. Reason: at fixed mass and `J -> infinity` the Legendre-type polynomial drops out for `p > 0`, and what remains is a traceless diagonal matrix. If it is nonnegative it is zero at every mass, and a moment argument then removes all weights.
2. **Certificate against higher null constraints.** The amplitude `M^(1) = 0`, `M^(2)(s,u) = [1/(mu-t)][1/(mu-s)+1/(mu-u)]` has `G = g_YM = g0^(1) = 0` and `g0^(2) = 2/mu^2`, and its densities are strictly positive in all six channels at every allowed spin. A positive kernel with zero `g0^(2)` coefficient must vanish on it, for every `mu > M^2`. So adding any crossing null kernels does not help a normalization by `G` alone.

## Claims

1. The printed kernels have large-spin limits that are traceless for every mass, and this forces every smeared positive semidefinite combination to vanish (Theorem 1).
2. The amplitude above has `G = g_YM = g0^(1) = 0`, `g0^(2) = 2/mu^2`, and strictly positive densities in all six channels (Lemma 2). It equals `(2mu+t)/((mu-s)(mu-t)(mu-u))`, a close relative of the infinite spin tower, Eq. (39) of the source.
3. It is annihilated by all null constraints of Eq. (71). Hence no normalization by `G` alone exists with higher null constraints added (Lemma 3, Theorem 2).
4. With finitely many higher null constraints, a positive normalization that contains `G` must satisfy `0 < gamma < (3/4) delta`, where `gamma` and `delta` are the coefficients of `g0^(1)` and `g0^(2)` (Theorem 3, without the gluon sum rule). The amplitudes used here have `B != C` in the notation of the proof and violate the strict Regge condition on the single-trace part. They are certificates for functionals, not amplitudes of the stated setting. The main answer does not use this claim.
5. For `D + aE + cF + bG` with `b >= 0` and any nonnegative wavepacket, the singlet entry is negative at large even spin for every mass `m > M`. For Eq. (74) with `p^(3/2)` this happens already at `J = 2` for `m^2 = 1.21 M^2`.
6. Claims 1 to 3 hold for every `N > 2` and every spacetime dimension `D >= 4`, with the kernels defined by the structural form in Section 7 of `proof.md`. Only `N = 32`, `D = 10` was compared with the printed kernels of the source.

## Hypotheses

The weights are finite real signed measures (functions and point weights are included), and `f_D/p^2` is finite. Every set of weight functions with `f_D/p^2` integrable and absolutely convergent smeared entries is covered (Remark 1.2 of the proof). Weights whose smearing converges only conditionally are not treated. Positivity is used only for `m > M`. In claim 1 it is used only for large `m` and large `J`. In claim 3 a null kernel must have a convergent average on the amplitude, which is automatic for finite combinations of Eq. (71). For infinite sums it is an assumption.

## Reproduce

`python3 -I verify.py` (needs sympy, numpy, mpmath, under one minute). It reads `certificate.json` and prints one line per claim. The output is in `check_output.txt`. The program checks the algebra exactly and adds floating-point illustrations. The analytic steps (dominated convergence, Weierstrass, reflection) are in the proof only. The proof is in `proof.md`.

## Closest earlier results

arXiv:2606.09980, Section 3.3, poses the question, notes that the forward matrices are traceless, and says that its failed search "does not constitute a proof of impossibility". arXiv:2411.04857, Table 3, shows that exchange in channels 1, 2 and 5 alone forces `G = 0`. Infinite spin tower amplitudes are known. New here are the three theorems and the use of the amplitude above as a certificate. The proof is short and starts from the traceless forward matrices noted in the source. The new part is the step to smeared kernels at every mass and to arbitrary weights.

## What stays open

Whether a mixed normalization inside the window of claim 4 becomes positive when higher null constraints are added. Infinite sums of null constraints without a convergent average on the certificate amplitude are not covered. The question as posed asks for `G` alone and is settled.
