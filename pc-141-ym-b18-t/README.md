# Three-dimensional U(1) lattice gauge theory (Wilson action): explicit string tension at every coupling

PC-141, block YM-B18.

**Result.** For every b > 0, every free finite box and every R x T rectangle with R, T >= 1, the Wilson loop is at most exp(-sigma(b) R T). There is no perimeter term and no least size (c = 0 and R_1 = 1 in the notation of the block). Two explicit tensions are proved:

- sigma_1(b) = artanh(e^{-2b}/(1+b)) exp(-pi^2 v(0) S(b)) >= 0.73 e^{-(2+pi^2 v(0)) b}/(1+b), exponent below 4.4944,
- sigma_2(b) = 0.003 (1+b)^{-3/2} e^{-lambda b} with lambda = 1 - pi^2/12 + pi^2 v(0) < 2.6720.

Here v(0) = 0.25273... is the lattice Green function of Z^3 at the origin. The explicit exponents proved before for this action were 941.3 (arXiv:2611.38488) and 36.42 (public issue #7432), both for large b only. A numerical fit gives 2.561(22) (arXiv:2503.05354, equation (5)). For the Villain action the rate pi^2 v(0) = 2.4944 is a lower bound of Goepfert and Mack.

**Method.** Dual integer heights on the cubes, two copies, and the parity of the heights. A half charge is moved along each vertical column. In sigma_1 it jumps from cube to cube. In sigma_2 it moves in many small steps along each bond, and a Cauchy-Schwarz inequality for the two-copy form turns the loss e^{-2b} into its square root. No cluster expansion and no multiscale analysis is used.

## Claims

1. Theorem 1: the bound with sigma_1 for every b > 0, every free box, all R, T >= 1.
2. Theorem 2: the bound with sigma_2 for every b > 0, every free box, all R, T >= 1.
3. Corollary 3: the same bounds at b = n beta' for closed subgroups of U(n) that contain the scalars, weight exp(beta' sum Re Tr U_p), normalised trace.
4. Theorem 4: the tension of the infinite volume limit is exponentially small in b. As b tends to infinity, -log(sigma(b))/b stays between 0.3215 and 2.6720.

All four are proved in `proof.md`. `verify.py` certifies the numerical constants and one inequality on a rectangle (Lemma 5) with outward rounded intervals. It also tests every inequality on small boxes in floating point. These tests are not part of the proof.

## Values

| b | closed form of sigma_1 with S = b + 1/8 | sigma from (5.3), few parameters tried | closed form sigma_2 |
|---|---|---|---|
| 1 | 4.0e-3 | 1.3e-3 | 7.3e-5 |
| 2 | 3.0e-5 | 3.0e-5 | 2.7e-6 |
| 4 | 2.2e-9 | 4.7e-8 | 6.1e-9 |
| 8 | 1.9e-17 | 3.6e-13 | 5.7e-14 |
| 16 | 2.5e-33 | 6.7e-23 | 1.1e-23 |

These are lower bounds of the tension, rounded down from floating point. For b up to 1.4 the Ising comparison of public issue #12793 is better (0.1124 at b = 1). It stops at b = 1.529.

## Reproduce

`python3 -I verify.py` (numpy, scipy, mpmath, about 10 seconds on one core). The output is in `check_output.txt`.

## Closest earlier results

- T. S. Tomar, arXiv:2611.38488, Theorem 1.2: area law at every b with a perimeter term and sizes >= R_1(b), explicit tension for large b with exponent 2.49436 K, K > 377.38. The qualitative statement of the block is due to that paper. The proof here is independent of it. Only the mixture formula of Hartman and Watson is quoted from it, for Theorem 4.
- Public issue #7432: K = 14.60, exponent 36.42.
- Public issue #15433 states W <= exp(-sigma R T) for all R, T >= 1 in every free box, with sigma the true tension of the free infinite volume limit. It does not prove sigma > 0 at every coupling. Together with arXiv:2611.38488 it gives c = 0 and R_1 = 1 at every b, with a tension that is not explicit. At strong coupling c = 0 and R_1 = 1 were already stated in public issues #7343 and #8703. So c = 0 and R_1 = 1 alone are not new here.
- Corollary 3: the comparison of groups containing the scalars with U(1) is due to Froehlich (1979). It is Proposition 9.1 of arXiv:2611.38488, and Corollary 1.3 there gives an area law for these groups. New here is only the explicit rate.
- D. van Engelenburg and M. Lis, arXiv:2303.08596: Green function bound for the variance of dual heights (Corollary 3.1) and Ginibre inequalities used through duality (Lemma 5.2). Lemma 7 and Lemma 2(b) here are close to these.
- Public issue #12793: Ising comparison, b <= 1.529, better for small b.
- Goepfert and Mack 1982: Villain action. Ito 1982: upper bound for the Villain action.
- Lebowitz and Pfister 1981: differential inequality for the Ising interface. We could not open this paper, nor the later papers on random surfaces of the 1980s. So an earlier parity argument for heights cannot be excluded.

New here: an explicit tension at every b, the exponent 2.672, and a proof that does not use the multiscale expansion.

## What stays open

- The exact exponent for the Wilson action.
- A tension uniform in N for U(N) at fixed coupling of Re Tr. Corollary 3 has b = n beta' and is not uniform. A remark in `proof.md` gives a uniform rate if public issue #15428 is correct, which we did not check.
