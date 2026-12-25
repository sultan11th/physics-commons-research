# Large-period reflection residuals of approximate caustics near a circle

**Question.** For a polynomial deformation of the unit circle of degree at most `n`, let `E` be the reflection residual of the truncated `p/q`-lift. For fixed small `ε ≠ 0`, is `sup|E| = O(exp(−q log(1/|ε|)/n)) = O(|ε|^{q/n})` as `q → ∞`? (arXiv 2503.07488, Section 6.3.)

**Answer: no, for the bound as stated, which has no constant inside the exponent.** The source's own numerics (the additive constant `ξ` in the exponent) already point to such a constant. So the main content is what can be said about it:

- The bound fails without any rescaling of `ε`, for the standard ellipse family and `p/q` near `1/2`.
- No bound `(C|ε|)^{q/n}` can hold with a constant `C` that is uniform in `p`.
- For every family and fixed `p`, the bound `(C|ε|)^{q/n}` with `C` depending on the family and on `p` is true.
- For `p = 1` the bound without a constant fails for scaled ellipses at every small `ε`, and for typical families of every degree `n`.

## Claims

1. **Failure without rescaling, and no constant uniform in p (Theorem 2, consequences ii and iii).** For `h = (1 + ε cos 2ψ)^{1/2}`, `n = 2`, and every fixed small `ε ≠ 0`, the bound fails when `q` is even and `p/q` tends to a limit in `(0.38498, 0.5)`. For every `C` the bound `(C|ε|)^{q/2}` fails for limits close to `1/2`.
2. **Corrected bound (Theorem 3).** For every admissible family and fixed `p` there are `C_1` and `r > 0`, independent of `q`, with `sup|E| ≤ C_1 ω² (|ε|/r)^χ`, and `χ ≥ q/n`. An admissible `r` is explicit.
3. **Ellipses at every small ε (Theorem 2, consequence i).** For `h = (1 + a cos 2ψ)^{1/2}` and every small `a ≠ 0`, for all large `q` and for `p/q` away from `1/2` and from one exceptional value near `0.3124`, `sup|E| ≥ c q^{−4} (|a|/(8cos²(πp/q)))^χ`. With `a = Mε`, `M > 8`, `p = 1`, the bound fails for every small `ε ≠ 0`. Adding `ε cos ψ` removes all symmetry and changes nothing.
4. **Failure is typical, for every degree n (Theorem 1).** Add `Σ c_k ε^k cos(nkψ)` to any admissible family, with `c_k` independent and uniform on `[−M^k, M^k]`, `M > 1`. For `p = 1` and every fixed small `ε ≠ 0`, almost surely `sup|E| ≥ 4 q^{−2} (M|ε|)^{q/n}` for all large `q` in `2nZ`.
5. **Exact identities.** `E(t) = ∫ R(ζ+s) sin s ds` over `[−θ(t), θ(t+ω)]` with `R = h + h''`, its companion for `2R(ψ)(1−cos θ)`, the exact lift of an ellipse, and the expansion of its nome.

All claims are proved in `proof.md`. The numerics are not used in the proofs.

## Reproduce

`python3 -I verify.py` (numpy and mpmath, one core, about a minute). It prints `CLAIM n: PASS` for each claim and exits 0 only if all pass. `python3 -I verify.py 2 4` runs only the listed claims. The saved output is `check_output.txt`.

What the program does and does not do: it tests the identities and inequalities used in the proofs, and it shows the effect at finite `q`. It cannot test the theorems themselves, because they concern `q → ∞` and the constants `c`, `q_0`, `a_1` of Theorem 2 are not explicit. For claim 2 it uses exact norms of `h_k + h''_k`, which are at most the bounds `D_k` in the proof. The `r` it prints comes from a step search and is not the largest admissible value.

Samples, largest value on finitely many orbits, so lower bounds for the supremum:

- `h = (1 + ε cos 2ψ)^{1/2}`, `ε = 0.002`: `sup|E|/ε^{q/2}` is at least `5.2e17`, `1.2e27`, `5.4e42` for `p/q = 17/40, 19/42, 29/64`.
- `h = (1 + 16ε cos 2ψ)^{1/2}`, `ε = 0.005`, `p = 1`: `sup|E|/ε^{q/2}` is at least `5.1e6`, `4.9e19`, `9.6e37` for `q = 16, 40, 72`.

## Relation to earlier work

The closest earlier result is arXiv 2503.07488: `E = O(ε^χ)` for fixed `q`, and numerics that suggest an additive constant in the exponent. That such a constant matters is not a new idea. The proofs are new: failure of the bound without the constant, its typicality, its failure without rescaling, and the corrected bound for every family at fixed `p`.

Ellipses keep their resonant caustics, so their exact lift has residual zero. The question is about the truncated lift, which has a nonzero residual. Claims 2 and 4 are not about ellipses.

## What stays open

A lower bound for a prescribed non-elliptic family such as `1 + ε cos 3ψ`, the sharp value of the threshold for `M` at `p = 1` (8 is not claimed sharp, and the numerics suggest that `M` slightly above 1 is enough), the optimal dependence on `p`, and the asymptotic formula suggested by numerics.
