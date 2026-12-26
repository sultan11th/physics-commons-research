# Four-loop test of the two small-x helicity intercepts: a partial result

**Question.** Bartels, Ermolaev, Ryskin (BER) and the revised shock-wave evolution give 504 and 496 for the coefficient of `(alpha_s Nc/2pi)^4/omega^7` in the gluon-gluon helicity anomalous dimension. Which is right, and why do they differ?

**Result in short.** The evidence here supports the BER value (504, intercept between 3.66393 and 3.66394 in units of `sqrt(alpha_s Nc/2pi)`). It is not a proof that 504 is the QCD value or that 496 is wrong. There are three parts of different strength.

* **Proved.** Add one explicit term `E` to the shock-wave equations for the neighbor dipole amplitudes. For constant initial conditions the anomalous dimensions are then equal to those of BER at every order, at large Nc and at large Nc and Nf.
* **Proposed.** `E` stands for an unpolarized gluon that is softer than the previous polarized gluon but lives longer. The published neighbor equations cut this region. The argument is a leading-logarithmic region argument and not a diagram calculation. So this is a candidate for the cause of the discrepancy.
* **Tested under assumptions.** With two unproved factorization assumptions, (A1) and (A2) in `proof.md`, the exact two-loop gg to gg amplitude gives the second coefficient of the color-octet amplitude as `f_2 = 1`. This agrees with the BER octet input. The shock-wave approach has no octet amplitude, so the test does not count against it. The test fixes `f_2` only. The number 504 follows from it only together with the BER singlet equation, which arXiv:2304.06161 doubts, or by the separate route through `E`.

## Claims

1. The published large-Nc shock-wave equations give 4, 8, 56, 496, 4824, 49552. With `E` in both neighbor equations they give 4, 8, 56, 504, 4920, 50552, the BER coefficients.
2. Theorem 1. At large Nc, with `G^(0) = 0` and `G_2^(0) = 1`, the equations with `E` have the BER anomalous dimension at every order. The proof is in `proof.md`, and the program checks its lemmas.
3. Theorem 2. At large Nc and Nf, with `G_2^(0) = 1` and zero for the other amplitudes, the equations with `E` have the BER 2x2 anomalous dimension matrix at every order, for every Nf/Nc. Theorem 3 extends both theorems to arbitrary constant initial conditions: the evolution equation gets a source that does not depend on the dipole size, and the anomalous dimensions stay the same. The program checks all of this through five loops with Nf/Nc symbolic.
4. Under (A1) and (A2) the exact two-loop amplitude gives `f_2 = 1`, and an Nf coefficient -3/16. Both agree with the BER octet input. The program checks the arithmetic on coefficients typed in from the paper. It cannot check (A1) or (A2).
5. The two octet equations differ by the real-minus-virtual term `int_0^y du [f(u)f(y-u) - f(y)] = -y^3/6 + ...`. In the common formula for the anomalous dimension this gives 504 - 496 = 8.
6. The largest real roots of the two branch-point conditions lie in (3.66393, 3.66394) for BER and in (3.66074, 3.66075) for the shock wave.

## Limits of the evidence

* **The term `E` was not found blind.** Weights were scanned first, with the term in one of the two neighbor equations only. The first argument left out the second equation and gave 488. That part was added after the mismatch was seen. The table is in `proof.md`, section 2. The six-loop agreement, the all-order theorem and the Nf dependence then followed without a further choice.
* **The part of `E` for `Gamma_2` is the weakest step.** `E` in the equation for `Gamma` continues a published real-minus-virtual term across the lifetime boundary. `E` in the equation for `Gamma_2` has no published counterpart, and its integrand jumps at the boundary. Without this part the coefficient is 488.
* **Uniqueness is not shown.** `E` is sufficient. Another completion could give the same anomalous dimensions.
* **The source of the diagram argument says the opposite.** arXiv:1610.06197 finds that both energy orderings contribute, and then says "Such contribution is included in Eqs. (16)." `proof.md`, section 2, explains why this work reads eq. (16b) differently: its upper limit cuts the unpolarized terms too, and the exact real-virtual cancellation of the source holds for amplitudes that do not depend on the dipole size, where `E` also vanishes.
* **The amplitude test has little redundancy.** Two constants are fitted at tree level and one loop. Two two-loop numbers remain as tests. (A2) identifies a color-ordered partial amplitude with the BER octet partial wave, without a projection on signature or color.

## Reproduce

`python3 -I verify.py` from this folder. Standard library only, exact rational arithmetic, a few seconds. The output is in `check_output.txt`. `src/mutations.sh` breaks six inputs one at a time, and the checker fails each time (`runs/mutations.txt`). `src/iterate.py` and `src/iterate_nf.py` are the first, separate sympy versions of the iteration, with results through seven loops in `runs/`. `src/grid_check.py` (numpy, about 25 seconds) is an independent numerical solution of the equations with quarks at finite coupling, with output in `runs/grid_check.txt` and its convergence in `runs/grid_convergence.txt`.

## Closest earlier results

* arXiv:2304.06161, eqs. (66), (78) and Appendix A: both predictions, 496 and 504, with the cause left open. It suggests that BER may miss hard non-ladder gluons.
* arXiv:2604.04765, section 3.3, and arXiv:2611.40677 still call the disagreement open.
* arXiv:2611.40677 adds a symmetric color-octet two-gluon state that the usual infrared evolution equations miss in the quark non-singlet sector. That paper states that its contribution vanishes at large Nc with fixed Nf. This work does not examine whether such a state matters for helicity beyond that limit.
* arXiv:1610.06197 contains the lowest-order diagrams on which the argument for `E` builds.

New here: Theorems 1 to 3, the candidate region with its explicit term, and the two-loop evidence on `f_2`.

## What stays open

* Whether 504 is the QCD value. This needs a direct four-loop calculation or an equivalent proof.
* A diagram calculation that confirms or refutes `E`, and a proof of (A1) and (A2).
* The three-loop amplitude test of the next octet coefficient, with nothing left to fit: 1/360 for BER and 1/72 for the shock-wave form as coefficient of `L^6`. It was not done. The exact amplitudes of arXiv:2112.11097 are in ancillary files that were not available in this work.
* Whether `E` is unique, and initial conditions that are not constant.
* The term `E` with saturation (S different from 1) and at finite Nc.
