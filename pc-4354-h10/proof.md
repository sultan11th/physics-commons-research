# A bounded energy correction on the 16x16 lattice: definitions, proofs, protocol, result

## 1. Setting

Periodic 16x16 square lattice, N = 256, t = 1, t' = 0, U = 8, 112 up and 112 down electrons. H is the Hubbard Hamiltonian in the configuration basis x. It is real and symmetric. The base function psi is the published state `proj16x16-t0-nv4` of arXiv:2611.26604, evaluated with its own activation function (tanh form of GELU). Put Eref = -0.760115 N and h = H - Eref. On the support S = {x : psi(x) != 0} define

- e(x) = (h psi)(x) / psi(x),
- w_xy = h_xy psi(y) / psi(x) for y != x, and Z(x) = sum_y |w_xy|,
- V(x) = U times the number of doubly occupied sites,
- f(e) = e / sqrt(1 + (e/c)^2) with c = 8, so |f| < c.

The state is phi(x) = (1 + a f(e(x))) psi(x) on S and phi(x) = 0 elsewhere, with a = -0.03. Since |a| c = 0.24 < 1, phi has the signs of psi. The function phi is fixed: it has no free parameter and no random element. E(phi) = <phi|H|phi>/<phi|phi> is therefore an upper bound to the ground state energy of the sector.

Below, p(x) = psi(x)^2/|psi|^2 and E_p is the average over p. The short form f(x) means f(e(x)), and f psi is the function f(x) psi(x) on S and 0 elsewhere.

## 2. Lemma 1 (energy)

For every real function f on S,

E(phi) - Eref = E_p[A] / E_p[B], with A(x) = e(x) + 2 a f(x) e(x) + a^2 f(x) (h f psi)(x)/psi(x) and B(x) = (1 + a f(x))^2.

Proof. <phi|h|phi> = <psi|h|psi> + a <f psi|h psi> + a <psi|h|f psi> + a^2 <f psi|h|f psi>. Since h is real and symmetric, the two middle terms are equal. Each of <psi|h psi>, <f psi|h psi> and <f psi|h (f psi)> is a sum over x in which the left factor vanishes outside S. On S, write the summand as psi(x)^2 times e(x), f(x) e(x) and f(x) (h f psi)(x)/psi(x). Division by |psi|^2 gives E_p[A]. In the same way <phi|phi>/|psi|^2 = E_p[B], and B >= (1 - |a| c)^2 > 0. QED.

For f(x) = e(x) this is the one-step Lanczos energy of Sorella (arXiv:cond-mat/0009149).

**Sampled neighbour.** (h f psi)(x)/psi(x) = (V(x) - Eref) f(x) + sum_y w_xy f(y). Draw y with probability |w_xy|/Z(x). Then Z(x) sign(w_xy) f(y) has the conditional mean sum_y w_xy f(y). The average of K(x) independent draws has the same mean for every rule K(x) >= 1 that depends on x only. So A may be replaced by the sampled value without a change of E_p[A].

## 3. Lemma 2 (controls with mean zero)

For every real function F on S, E_p[ sum_y w_xy (F(x) - F(y)) ] = 0.

Proof. For x and y in S, p(x) w_xy = h_xy psi(x) psi(y)/|psi|^2. This is symmetric in x and y, and F(x) - F(y) is antisymmetric. For y outside S the weight w_xy is 0. The double sum is finite, so it vanishes. QED.

This identity is known. It is the zero-variance construction of Assaraf and Caffarel (arXiv:cond-mat/9911396, Eqs. 5 to 7) with the trial operator h_xy - delta_xy (h psi)(x)/psi(x), which annihilates psi, and the trial function F psi. The proof is given to keep the text complete.

With one drawn neighbour the quantity Z(x) sign(w_xy)(F(x) - F(y)) has mean zero over x and y. It is used here as a test of the run, because it fails when the samples do not follow psi^2 or when the weights are wrong. It does not enter the energy. In the run some of these controls deviate by more than expected. The README describes this and the search for a cause.

## 4. Lemma 3 (second moment with a bound that does not depend on psi)

Let |f| <= c and let A be the value with K(x) >= 1 drawn neighbours. Then

E[A^2] <= 3 [ (1 + 2|a|c)^2 E_p[e^2] + a^4 c^4 E_p[(V - Eref)^2] + a^4 c^4 E_p[Z^2] ], and E_p[Z^2] <= (4 * 224)^2, E_p[e^2] <= |h|^2,

where |h| is the operator norm of h.

Proof. |sampled mean of Z sign(w) f(y)| <= Z c. So |A| <= (1 + 2|a|c)|e| + a^2 c^2 |V - Eref| + a^2 c^2 Z. The first bound follows from (u+v+w)^2 <= 3(u^2+v^2+w^2). Let T be the matrix of absolute values of the hopping elements. Then Z(x) = (T|psi|)(x)/|psi(x)| on S, so E_p[Z^2] <= |T |psi||^2/|psi|^2 <= |T|^2. T is symmetric and each row has at most 4 * 224 entries equal to 1, so its norm is at most 4 * 224. Finally E_p[e^2] <= |h psi|^2/|psi|^2 <= |h|^2. QED.

The primary estimator subtracts b1 (e - m1). Its second moment is bounded in the same way. The bound holds however small psi is at some configuration.

**What this does not say.** The bound is weak in size. Near a zero of psi both e and Z grow like 1/|psi|, so the density of A is expected to fall like |A|^-4, as for a plain local energy. Trail (arXiv:0909.5505) derives this law for continuum systems. On a lattice it is a heuristic, and nothing in the proof uses it. The variance is bounded, higher moments are not. The bound contains |h|^2, which is at least 1.1e6 here (a configuration with 112 double occupancies has the diagonal element 896 + 194.6), against a measured second moment of about 4. On a finite configuration space every estimator has a finite variance, so the content of the lemma is only the uniformity in psi. It is not a certified error bar. The error bar here is of the same kind as that of an ordinary variational Monte Carlo energy. For the linear state f = e the second moment contains E_p[e^4], which has no bound independent of psi. It grows like 1/psi(x0)^2 when one amplitude psi(x0) goes to 0. The checker shows this on a small cluster.

## 5. Estimators

Primary: E1 = Eref + mean(A - b1 (e - m1))/mean(B). Second: E2 also subtracts b2 (e^2 - m2). Here m1 = E_p[e] and m2 = E_p[e^2] are taken from the published measurement of psi (64 sweeps of 8192 chains). For fixed b1 and b2 and exact m1 and m2 both have the limit E(phi), because the subtracted terms have mean zero. The errors of m1 and m2 are added (Section 6). The number e^2 has no variance bound that is independent of psi, so Lemma 3 covers the primary estimator only.

The level of the energy therefore rests on the published mean energy of psi. What this run determines by itself is the gain E(phi) - E(psi). The value without any outside input is reported next to it.

## 6. Protocol and errors

`protocol.md` was fixed before the run. Its hash is in `log.md`. The chains start from the public configurations 6926 to 8191. Before each measurement they are moved by our own Metropolis steps. The proposal picks one of 224 electrons and one of 4 directions, both uniformly. The reverse move has the same probability, so the acceptance min(1, psi(x')^2/psi(x)^2) leaves psi^2 invariant.

The two measurements of one chain are averaged first. The standard error is that of the linearised ratio over the 1266 chains. The outside error is the standard error of the fixed combination b1 e + b2 e^2 over 16 blocks of 4 published sweeps, which includes the correlation of m1 and m2. Both are added in quadrature.

**Correlation of the two errors.** The published mean is taken over 64 * 8192 = 524288 samples, and the start configurations of our 1266 chains are among them (the last sweep). So the two errors are not strictly independent. Let R be the average over chains of the linearised chain values without the published term, with standard deviation s_R per chain, and let O = b1 e + b2 e^2 have standard deviation s_O. Different chains are taken as independent. If at most k published sweeps of a chain are correlated with its later measurement, each with correlation at most 1, then |cov| <= k s_R s_O/524288. With k = 3, s_R = 0.47 and s_O = 2.05 (estimated from the run) twice this covariance is at most 6.1 percent of the variance of the primary estimator, and E + 3 sigma would be -0.760440 instead of -0.760444. For the second estimator it is 9.2 percent and -0.760424 instead of -0.760428. The value k = 3 is an assumption. Without it, the standard deviation of a sum is never larger than the sum of the standard deviations. Adding the two errors linearly gives E + 3 sigma = -0.760415 for the primary estimator, still below -0.7603. For the second estimator it gives -0.760395, which would miss its threshold -0.7604. All these numbers are printed by the checker.

## 7. Relation to #9755

Issue #9755 reported the linear state with a = -0.04 on the same published network, E/N = -0.7607196(1250). Two points in its public code were found while comparing. Neither overturns its result.

1. **Activation.** Its evaluator uses the erf form of GELU (`src/nngpeps_nv4.cpp`, line 280: `0.5f * v * (1.0f + std::erff(v * INV_SQRT2))`). Our double precision program confirms this. For public configuration 0 the unprojected log amplitude is 31.40834 with the erf form and 31.50852 with the tanh form. #9755 quotes 31.40832 and 31.40835. The published network uses the tanh form. So its base function is a slightly different one. On 384 chains the infidelity of the two is about 1.5e-5. On 40 chains with paired local energies the energy difference per site (erf minus tanh) is +0.3e-5 +- 1.9e-5. This is compatible with zero, and its size is not excluded to be comparable with the margin of 4.4e-5 in #9755.
2. **Proposal factor.** Its burn-in picks one of the n(x) allowed hops uniformly and accepts with the ratio of psi^2 only, without n(x)/n(x'). The stationary law of that chain is psi^2 n(x), not psi^2. In its archive no drift of n(x) is seen after 64 proposals (+0.05 +- 0.12, against +0.92 for a full drift). A full reweighting by 1/n(x) changes the energy at a = -0.04 by -6.0e-6 +- 3.2e-6 per site. Our sampler uses a symmetric proposal and has no such factor.

The present state differs from that of #9755 in the bounded factor, in the coefficient and in the activation. The direct comparison is the linear state with a = -0.04 computed from our samples (claim 6).

A third remark concerns the variance. #9755 found var/N near 0.0117, below the published 0.012872(244). The published series explains this. The public chains are the last of 64 sweeps, and this sweep alone has var/N = 0.0116 in the authors' own data. The sweeps range from 0.0102 to 0.0233, as expected for a heavy tail.

## 8. Result

All numbers are per site. They come from 1266 chains with two measurements each. The program `verify.py` recomputes them from the stored lines.

| Quantity | Value | E + 3 sigma |
|---|---|---|
| Primary, state phi (a = -0.03, c = 8) | -0.760602 +- 0.000053 | -0.760444 |
| Second estimator, same state | -0.760534 +- 0.000036 | -0.760428 |
| Same state, no outside input | -0.760713 +- 0.000171 | -0.760202 |
| Linear state a = -0.04, both controls | -0.760532 +- 0.000276 | -0.759705 |
| Linear state a = -0.04, no outside input | -0.760961 +- 0.000200 | -0.760363 |

Only the first two rows were tests with a fixed threshold. Both passed. The other rows are reported for comparison. The last row alone would be below the target. It is not claimed, because it was not a test fixed before the run and the estimators of the linear state spread by 4.3e-4 on the same samples.

**Dependence on the published mean energy.** The primary estimator is, up to the factor 1.0263, the published energy of psi plus the measured gain. Its error of 1.07e-5 is included. The published energy belongs to the authors' evaluator, ours is a separate program for the same function. Both work in single precision. Let the two functions differ by a factor 1 + eta(x) with E_p[eta^2] <= s^2. To first order the energy changes by 2 E_p[(eta - E_p[eta]) (e - E_p[e])], which by the Cauchy-Schwarz inequality is at most 2 s sigma_e, with sigma_e the standard deviation of e. The largest difference of our single precision amplitudes from the independent double precision program in the checker is 3.9e-5. With s = 4e-5 and sigma_e = 2.0 the change is at most 1.6e-4 in total, or 6.3e-7 per site. This is negligible here. That the authors' program has an error of the same order is an assumption. It was not run. The mean energy of psi from our own samples, -0.760224 +- 0.000161, agrees with the published one.

**Error bars.** They are standard errors, used with the normal approximation. They are estimates and not certified bounds. The distribution of the chain values is skewed. For the primary estimator the long tail is on the low side, for the second one on the high side. The bootstrap over chains, with the outside error added, gives the 99.865 percent quantiles -0.760456 (primary) and -0.760421 (second). Both are below the threshold of their test.

**Gain.** With b1 = 1 the primary estimator is the published E(psi) plus the paired gain. The gain is -0.000490 +- 0.000052, the level is -0.760605 +- 0.000053 and E + 3 sigma is -0.760447. No fitted coefficient enters. For the linear state with a = -0.04 the gain is -0.000737 +- 0.000180 (#9755 reported about -0.00061), the level is -0.760852 +- 0.000180 and E + 3 sigma is -0.760312. This last comparison was made after the run. The paired difference of the bounded state minus the linear state is +0.000247 +- 0.000160.

**Local energies.** Twelve stored local energies were computed again with all hops in double precision by `src/full_eloc.py`. They are the three with the largest |e| in pass B and nine at equal steps. The checker rebuilds them from the stored amplitudes. The largest difference from the stored values is 0.0133 in total energy (chain 7699, e = -11.18), which is 5.2e-5 per site on that one configuration. Both signs occur. The differences are mostly a common factor from the single precision error of log|psi(x)|. The fixed function is strictly the one computed by the single precision program. The estimate above covers the effect on the mean.

**Symmetric form of the neighbour term.** By the symmetry used in Lemma 2, E_p[sum_y w_xy f(x) f(y)] = E_p[f(x)^2 sum_y w_xy] - (1/2) E_p[sum_y w_xy (f(x) - f(y))^2]. To see this, expand the square and use that sum_y w_xy f(y)^2 and sum_y w_xy f(x)^2 have the same mean, which is Lemma 2 with F = f^2. The diagonal part f(x)^2 (V(x) - Eref) and f(x)^2 sum_y w_xy add up to f(x)^2 e(x). So the part a^2 f(x) (h f psi)(x)/psi(x) of A can be replaced by a^2 [f(x)^2 e(x) - (1/2) Z(x) mean of sign(w) (f(x) - f(y))^2]. The mean is unchanged when the samples follow psi^2. With this form the primary estimator gives -0.760626 +- 0.000063 and E + 3 sigma = -0.760438. The shift of 2.4e-5 is small against the margin. This was computed after the run as a test of robustness.

**Splits.** Pass A alone gives -0.760613(74) and pass B alone -0.760592(72) for the primary estimator. The correlation of e between the passes is 0.09.
