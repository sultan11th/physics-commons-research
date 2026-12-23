# PC-90476: equal spacing minimizes the Dick energy for every pulse width 0 < d <= 1

**Result.** The answer to the question is yes. For all n >= 2, 1 <= k <= n-1, 0 < d <= 1 and every multiset X of n starts,
E(X) >= E(U), with equality only for translates of the grid U = (0,1,...,n-1).

## Claims
1. **Main theorem.** E(X) >= E(U) for all n, k, X and all 0 < d <= 1. Equality holds only for translates of U.
2. **Stronger form.** For every lambda > 0 the sum of |a_m(X)|^2/((2 pi m/n)^2 + lambda^2) is minimized by the grid, and only by its translates.
   The grid also minimizes the energy with weights m^(-p) in place of 1/m for 0 <= p <= 2. Uniqueness is claimed for 0 < p < 2 only, since p = 0 and p = 2 are limits.
   The comparison extends to independently placed rising edges a_i and falling edges b_i (pulse units, sorted and lifted to the line with period nT, T = 1/d) under the exact condition that the sum of b_i - a_i over one period is n.
3. **Short pairs.** With the grid potential V of the proof, K - alpha s - D(s) > 0 for 0 <= s <= 0.8, every lambda > 0 and every d <= 1.
4. **Long pairs.** R > 0.4552 V(1/2) for every lambda > 0 and every d <= 1, and twice the negative mass of a signed pulse of length s in [0.8,1) is at most 0.4552 (1-s)^2 (both quantities defined in Lemma 5).
5. **Convexity step.** 4 sin a(2p-0.3) >= 3 sin ap + sin a(1-p) for 0.4 <= p <= 0.5 and a(sin 0.3a + cos 0.3a) > 2, with a = pi/2.

Claims 1 and 2 are proved in `proof.md`. The proof uses the scalar inequalities 3 to 5, which `verify.py` checks in outward rounded interval arithmetic
over the full parameter range.

## Idea
Pair the sorted starts and ends so that the signed lengths s_i sum to n pulse units. Then f_X - k is a sum of n signed pulses, and the grid has all s_i = 1.
Use one trial function in the resolvent variational principle: the maximum of the grid profiles on the long pairs, minus the maximum of the low profiles on the gaps.
Because the pairing is monotone, a short pair never sees more than the profile measured from its own endpoints. Each pair then pays for itself.

## Reproduce
`python3 -I verify.py` (numpy and mpmath, about 25 seconds, one core). Saved output: `check_output.txt`.
The interval part computes its own enclosures of sin, cos and exp from Taylor polynomials with remainder bounds. It assumes only correctly rounded IEEE + - * /.
The program does not prove claims 1 and 2 by itself. Their lines mean that claims 3 to 5 hold and that floating point spot checks of the statement and of the trial bound agree. The proof is in `proof.md`. `src/` has the exploratory programs, which the proof does not use.

## Earlier work and what is new
The closest earlier result is public issue #4277 (D. Titov): the inequality for d <= 1/25, and for d < 1 only for alternating endpoints with long gaps.
The proposers' note has the local minimum, n = 2, aligned schedules and small d for fixed n. The variational principle, the outer box form and the supporting lines come from these two texts and are reused here.
New in the result: all d <= 1 without restriction, which closes the stated question, the comparison at every single lambda, uniqueness, and the other spectra.
New in the proof: the monotone pairing with signed lengths, one maximum-type trial function without merging intervals, and scalar inequalities valid for all lambda and d <= 1 at once.

## Open
Pulse widths d > 1 (the statement fails for some of them), other pulse shapes, unequal gains, and the stability estimate for near-minimizers.
The proof has not been checked by a proof assistant.
