# Two Bell pairs attain the Bayesian Nagaoka-Hayashi bound for a noisy qubit rotation

**Answer: yes, $`R_{\rm phys}=R_{\rm NH}`$.** For the stated experiment (two Bell pairs, uniform prior on the ball of radius $`\pi/4`$, noise $`1/2`$) the common value is $`0.10476410769506\ldots`$, and it is attained by an explicit measurement with 25 outcomes.

The proof gives more. For the same two-Bell-pair probe the equality holds for **every** rotation-invariant prior with bounded support and **every** noise level $`\lambda\in[0,1]`$, with a formula for the value.

## Claims

1. In the Bell basis the averaged operators $`A`$ and $`B_i`$ have the block structure and the closed forms of Lemma 2, for every isotropic prior and noise level.
2. The covariant family of measurements in Section 4 (12 icosahedron directions at two radii, and one outcome at zero) is positive and normalized.
3. For every $`\mu\in[0,3A_s]`$ there is an explicit feasible dual point, and $`R_{\rm NH}\ge\frac13\mathbb E|\theta|^2-g(\mu)`$.
4. At the minimizer of $`g`$ the measurement has exactly this cost. So $`R_{\rm phys}=R_{\rm NH}=\frac13\mathbb E|\theta|^2-\min g`$ for every isotropic prior with bounded support and $`0\lt \lambda\le1`$. The equality $`R_{\rm phys}=R_{\rm NH}`$ also holds at $`\lambda=0`$.
5. For the stated experiment $`0.10476410769506\lt R_{\rm NH}=R_{\rm phys}\lt 0.10476410769507`$, certified from an explicit measurement and an explicit dual point in rational interval arithmetic.

All claims are proved in `proof.md`. The program supports them as follows.
- Claim 1: exact polynomial identities.
- Claim 2: exact arithmetic in $`\mathbb Q(\sqrt5)`$ for the moment identities and for every block of the sum of the 25 elements, which covers all parameter values. The assembled sum is also tested with 50 digits (under claim 4) and in floating point in the qubit basis (under claim 5).
- Claim 3: the content of Lemma 4 as exact identities that do not contain the data. They cover the spin projectors, the images of the dual blocks and their norms, and the scalar sum that gives $`g(\mu)`$. In addition random exact rational instances with an exact test of $`S\succeq0`$.
- Claim 4: random instances with 50 digits. The proof for all priors is Section 5 of `proof.md`.
- Claim 5: rigorous rational intervals for both costs. The signs that Lemma 4 needs for $`S\succeq0`$ are certified by intervals at the exact data, which contain $`\pi`$.

The dual slack $`S`$ is singular, so a floating-point eigenvalue cannot certify $`S\succeq0`$. The certificate is the identities of claim 3 together with the signs of claim 5. As an illustration the program also builds the full $`64\times64`$ matrix at the stated data rounded to 40 digits and tests it exactly.

## Reproduce

From the folder that contains `verify.py`, run `python3 -I verify.py`. It needs numpy, sympy and mpmath, takes well under a minute, prints one line per claim and exits 0 only if all pass. `python3 -I verify.py 3` runs claim 3 alone. The saved output is `check_output.txt`.

`src/lp_check.py` is a separate floating-point check by cutting planes. It compares only the swap-even part of the gain, where the gain is the prior risk minus the risk. In six cases the cutting-plane gain approaches the closed form from below, to within 1e-6, so the risk approaches the bound from above (`runs/lp_check.log`). For the stated experiment the swap-even gain is about 0.01724. The swap-odd part $`4b_t^2/(A_o+A_e)\approx0.00136`$ is not in that log. The two ratios printed there have the sign of $`F(0)`$ and $`F(3A_s)`$ in the proof, not their values. `src/case_search.py` belongs to Remark 1 of the proof.

## What is new

**Closest earlier result.** The one-use case $`k=1`$ of this same channel is already proved in the public project PROMETHEUS phys-00014-p01 (https://github.com/ArtificialZeng/PROMETHEUS/tree/main/projects/phys-00014-p01, October 2026). It shows exact attainment for one Bell pair, for every noise level in $`[0,1]`$ and the uniform prior on the ball of radius $`\pi/4`$, with a four-outcome rotated Bell measurement. It is labelled a partial result, makes no claim for $`k=2,3,4`$, and leaves the original question unresolved. The present result settles $`k=2`$, which is the stated question, and covers all isotropic priors with bounded support. The one-use result is not claimed here.

**Other earlier results.** Bia and Gagatsos (arXiv 2607.15398) found agreement within numerical precision for the two-pair experiment and wrote "we do not prove attainment". Albarelli, Branford and Rubio (arXiv 2511.16645, appendix) proved attainment for two parameters on a single qubit.

**The step from one pair to two.** For one pair a projective Bell-type measurement is enough. For two pairs the proof needs a measurement at two radii and a dual point with antisymmetric multipliers, diagonalized by spin-orbit coupling.

New here are the proof of equality, the explicit optimal measurement and the explicit dual point for two pairs, and the extension of these to all isotropic priors and all noise levels. The reduction by rotation covariance is not new.

## What stays open

Nothing in the stated question. Not treated: more than two uses, optimized probes, and priors that are not rotation invariant.
