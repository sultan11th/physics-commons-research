# At least 1/100 of parameter length in [3.92,4] is stochastic for the logistic family

**Result.** For f_λ(x) = λx(1−x) the set Ω⁺ of parameters with an ergodic absolutely continuous invariant probability measure of positive Lyapunov exponent satisfies

|Ω⁺ ∩ [3.57,4]| ≥ |Ω⁺ ∩ [3.92,4]| ≥ 1/100.

The question asked for 10^{-6}. The bound also passes the milestones 10^{-4} and 10^{-2}. The proof is computer-assisted: `proof.md` reduces the theorem to finitely many inequalities, and `verify.py` checks them with complex balls whose radii are enlarged after every operation.

**Method in short.** Around the critical point take the interval V that is bounded by two preimages of the fixed point α. All returns to V are full branches. In 217 disjoint parameter intervals the first return of the critical point sweeps V once. Inside such an interval the parameter pieces are
fixed points of contractions, and their geometry is controlled by pseudo-hyperbolic diameters only. A return of the critical point to the central domain starts a new level with explicit new constants. A recursion bounds the total fraction of parameters that are ever discarded. A kept parameter has no attracting cycle, and by Lyubich's theorem almost
every such parameter is stochastic.

## Claims

1. Test, not a proof: the ball arithmetic of the checker encloses the true values in 13,500 random comparisons with 50-digit arithmetic, even with an enlargement 1000 times smaller than the one in use. What the enclosures rest on is stated below and in Section 9 of the proof.
2. The table `loss_table.npy` satisfies F(T) ≤ T in all 58,725 cells. By Proposition 5 it bounds the discarded fraction at all levels after the first.
3. The geometric hypotheses (G1) to (G7) of the proof hold for 217 pairwise disjoint base parameter intervals.
4. **Main theorem:** the measure of stochastic λ in [3.92,4] is at least 0.01194, so at least 1/100.
5. Local densities: at least 98.9 percent of [3.998921056, 3.998925272] and at least 76 percent of [3.995962344, 3.996468436] is stochastic.

## How to reproduce

`python3 -I verify.py` from inside this folder (numpy and mpmath, about 4 minutes on one core, exit code 0 if all claims pass). `--jobs N` uses N processes. The saved output is `check_output.txt`. The run writes `runs/pieces.csv`, the list of the 217 intervals with their loss bounds.
Six kinds of wrong input are negative controls and must be rejected.

Files: `proof.md` (full proof), `verify.py`, `loss_table.npy` (certificate), `src/make_loss_table.py` (how the table was found), `src/independent_tests.py`, `src/independent_loss_test.py` and `src/independent_disjointness_test.py` (sampling tests that share no code with the checker, output in `runs/independent_tests.txt`), `runs/inflation_runs.txt` (the checker with other enlargements), `sources.md`, `log.md`.

## Rounding

The checker uses double precision with enlarged radii, not directed rounding. The enlargement per operation is 4·10^{-13}, about 1000 times the error of the basic operations. Complex roots, exponentials and logarithms are certified at run time from basic operations. For real library functions a relative error below 10^{-12} is assumed.
All printed numbers are the same with the enlargement 4·10^{-16}. With 4·10^{-12} only 66 of the 217 pieces pass, and they alone still give 0.01007 > 1/100.

## Closest earlier results

- S. Luzzatto and H. Takahasi (2006, arXiv math/0508302): more than 10^{-5000}, from an interval of length 10^{-4990} at the end point a = 2.
- Yu-Ru Huang (PhD thesis, University of Maryland, 2012, Theorem 1): relative measure at least 1.58382·10^{-16} in T₀ ≈ [3.99512595000, 3.99513000706], so about 6.4·10^{-22} in absolute terms. The statement was read in the full text, its proof was not checked. This is the best earlier explicit bound we found.
- M. Shishikura announced a puzzle and parapuzzle approach to the measure (talks in 2012 and 2013). We found an abstract and a programme entry, both without a number. We have not seen the slides and cannot exclude a number in them. Buff and Hubbard have a qualitative puzzle proof of Jakobson's theorem.

The idea to use puzzle pieces in the parameter plane is theirs. New here are the explicit scheme and the bound 1/100.

## What stays open

The milestone 1/10. Numerical estimates of the full measure are near 0.386. The proof gives no explicit Lyapunov exponent, and it depends on Lyubich's theorem that almost every real quadratic map is regular or stochastic.
