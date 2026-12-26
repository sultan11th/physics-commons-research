# Three isochronal steady Euler flows in one vessel

**Question.** Can one smooth bounded simply connected planar vessel hold two isochronal steady Euler flows that are not constant multiples of one another? This is Open Question 4 of Drivas and Elgindi (arXiv:2203.17221, Section 3.3): "For each simply connected domain M, is there at most one (modulo scaling) smooth isochronal flow?"

**Answer.** Yes. Two such flows can exist in one vessel, and even three. This is a full solution of the question. It is a counterexample to uniqueness, so "at most one" in Open Question 4 is false.

**Theorem.** Let M(α,ε) be the vessel |y| < ε(√(1-x²) - (2α/3)(1-x²)^{3/2}), |x| < 1. Its wall is a real analytic simple closed curve. For every small δ > 0 and every small enough ε > 0 (depending on δ) there is α in (1/2-δ, 1/2+δ) such that M(α,ε) carries three isochronal steady Euler flows, smooth up to the wall, no two of them proportional. One is symmetric under x → -x. The other two are off-centre and are mirror images of each other.

**Mechanism.** At α = 1/2 the vessel changes from one hump to two humps. The symmetric flow then loses stability in the class of odd perturbations, and off-centre flows branch off.

## Claims

1. The Theorem above. Proved by hand in `proof.md` (Section 9 completes the proof). The checker only illustrates it with stored flows. Its line `CLAIM 1: PASS` is not a machine proof of the Theorem.
2. For ε → 0 there is an explicit isochronal limit flow ψ₀ = q - αq²/2, and the correction problem is solvable by smooth functions at every order in ε² (Lemmas 2 and 3, Proposition 4).
3. The leading quadratic form is coercive on doubly even functions with zero mean on every orbit, for |α - 1/2| ≤ δ* (Lemmas 5 and 6). The key is an exact trace identity.
4. The lowest odd eigenvalue of the linearised operator is positive for α = 1/2-δ and negative for α = 1/2+δ when ε is small (Lemma 7, Proposition 13).
5. At the stagnation point the common-period constraint allows only integer exponents, because a certain mean equals D/μ² exactly (Lemma 10). This gives the linear theory and the smoothness of the flows.

All five claims are proved by hand in `proof.md`. No numerical result is used in the proof.

## How to check

`python3 -I verify.py` runs in about 40 seconds on one core. Its output is in `check_output.txt`. It needs an interpreter that has all four packages numpy, scipy, sympy and mpmath. The stored output was made with Python 3.12.9, numpy 2.3.4, scipy 1.16.3, sympy 1.14.0 and mpmath 1.4.1.

- Lines marked EXACT are symbolic checks of the identities used in the proof.
- Lines marked NUMERICAL are illustrations. They test stored flows (`flows.json`) with an evaluation that is independent of the solver. Two vessels are stored, and each has a symmetric flow and an off-centre flow.

| ε | α | stagnation point of the off-centre flow | Lagrangian Euler residual | Jacobian spread | wall error |
|---|---|---|---|---|---|
| 0.1 | 0.543818 | x = 0.03 | below 4e-7 | below 2e-6 | below 3e-7 |
| 0.5 | 0.735676 | x = 0.05 | below 3e-8 | below 3e-7 | below 1e-10 |

The checker also prints a vorticity spread by the chain rule (below 5e-4 at ε = 0.1 and below 2e-4 at ε = 0.5). This number is not the accuracy of the flow. It comes from differentiating the small defect of the Jacobian, which amplifies it, mostly at the wall. The Lagrangian residual tests the same Euler equation along particles without dividing by the Jacobian, and it is much smaller.

- Lines marked control are wrong inputs that must be rejected.

The solver is in `src/`, its logs are in `runs/`.

## How the stored flows relate to the Theorem

- The flow at ε = 0.5 has α = 0.7357. This lies outside the range |α - 1/2| ≤ 1/10 and α ≤ 3/5 used in the proof. It shows the same family and the same mechanism. It is not an instance of the Theorem.
- The flow at ε = 0.1 has α = 0.5438, inside that range. It is still only an illustration, because the threshold for ε is not computed.
- Numerical remark. The lowest odd eigenvalue crosses zero at these values α* (`runs/crossings.log`):

| ε | 0.05 | 0.1 | 0.15 | 0.2 | 0.3 | 0.5 |
|---|---|---|---|---|---|---|
| α* | 0.5212 | 0.5434 | 0.5663 | 0.5899 | 0.6381 | 0.7344 |
| (α* - 1/2)/ε | 0.424 | 0.434 | 0.442 | 0.449 | 0.460 | 0.469 |

So α* - 1/2 is close to linear in ε. A formal harmonic oscillator computation predicts the slope (3/2)√(8/105) ≈ 0.414 for ε → 0 (Section 10 of `proof.md`). Neither the table nor the slope is used in the proof.

## What is new and what stays open

- Closest earlier result: Section 3.3 of arXiv:2203.17221. It proves uniqueness on the disk and existence of a flow near ellipses, and it asks the general question. New here is a class of vessels with several non-proportional flows, with proof.
- The threshold for ε is not explicit, so the theorem gives a family of vessels and not one certified numerical vessel. The values of δ and of the threshold for ε that the proof needs are not computed.
- Not studied: which vessels have a unique flow, stability of the new flows, the direction of the branch.
