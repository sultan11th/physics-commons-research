# The ice line resolution law holds globally

**Result.** For the diffusive ice line model truncated at Legendre degree 2N with two independent ice margins, the last truncation M(d) at which two admissible equilibria can share one threshold satisfies

```math
\lim_{d\to0} d^3\log^2(1/d)\,M(d)=\frac{1}{3\pi}.
```

There is no restriction on the margins. Arbitrarily small caps, arbitrarily narrow water belts and unequal margins are all included. The answer to the question is yes. The full proof is in `proof.md`.

## Finite d values lie above the limit constant, and this is not a counterexample

The last N with two stable branches is larger than H/(3 pi) at some moderate d. The claim is about the limit d to 0, where the logarithmic corrections die out very slowly.

| d | last N with two stable branches | H/(3 pi) | curvature balance at this d |
|---|---|---|---|
| 0.1 | 16 | 20.0 | 30.6 |
| 0.07 | 40 | 43.7 | 66.7 |
| 0.05 | 114 | 94.6 | 143.5 |

The curvature balance is the N at which the two competing curvatures of the proof are equal at this d, without leading order simplification. Its ratio to H/(3 pi) in leading closed form is 1.2956, 1.1425, 1.0236, 1.0033 and 1.0004 at d = 10^-3, 10^-10, 10^-100, 10^-1000 and 10^-10000. So it approaches 1 from above. The observed last N stays below the balance because N is an integer and the phase moves by about 0.5 to 0.8 per step at these d. The numbers at moderate d do not show the convergence. The proof does.

## Claims

1. **Limit law.** The limit above holds. For every kappa > 1/(3 pi), all small d and every N >= kappa H, with H = d^-3 log^-2(1/d), no threshold has two linearly stable equilibria.
2. **Polar exclusion.** For small d, every N >= kappa H (any fixed kappa > 0) and every opposite margin, a margin with colatitude at most 0.9 (d/12)^(1/3) is linearly unstable.
3. **Equal margins.** For small d and every N >= kappa H (any fixed kappa > 0), every linearly stable equilibrium has equal margins.
4. **Continuum edge temperature.** The exact formula e = 3U/4 + U m/(4(p+q)) + d U'/(2(p+q)) and its expansion with error O(d^2/alpha^2), uniform for colatitudes from a multiple of d up to the equator. The polar fold is at (d/12)^(1/3) to leading order.
5. **Positivity identity.** (B I + d^2 B' I')/W is the mean of Phi(gamma)(1 - cos phi) over a circle, with Phi >= d^-2 (K0(gamma/d) - K0(pi/(2d))). This gives the unstable sign on caps of size comparable to d.
6. **Lower bound and tails.** Below the constant there are truncations with two admissible equilibria. The omitted modes obey bounds that are uniform up to the poles, with up to three derivatives.

The number d_0 below which claims 1, 2 and 3 hold depends on kappa and is not computed. It shrinks as kappa decreases. For kappa near 0.02 the values d = 0.05 and d = 0.03 are not yet small enough for claim 2 (`verify.py` prints this). Claim 1 uses claims 2 and 3 only for kappa above 1/(3 pi), which is about 0.106.

All six are proved in `proof.md`. The program `verify.py` tests each one on finite cases.

## Reproduce

`python3 -I verify.py` from this folder. It takes well under a minute on one core, prints one line per claim and exits 0 only if all pass. It contains negative controls. `python3 -I src/random_test.py SEED CASES` is a separate test that shares no code with it. It ran on 144 random cases with d in [0.06, 0.13] and N between 1.6 and 5 times the scale H/(3 pi). Every case had exactly one stable equilibrium (`runs/random_test_summary.txt`).

## What the checks are

They are floating point tests of the lemmas and of finite cases. They do not prove the limit. In the first version of the check of claim 1 the program passed N where it needed the degree 2N. That was a programming error and it is fixed. The gates of that check were changed at the same time. The check now also compares Lemma 9 with its own stated error bound, for both derivatives, nine angles and four pairs (d, N). The error is at most 0.03 of the bound.

## What was known and what is new

The question, the constant, the stability test, the lower bound and the upper bound for margins a, b <= c with fixed c < 1 are in the note of X. Zhang and Z. Cui. That note states that no global upper bound is asserted. New here is the upper bound when margins may tend to a pole, that is claims 2, 3, 4 and 5, the uniform tail bounds in claim 6, and through them claim 1.

## What stays open

No explicit d_0(kappa) is given. The next term of the expansion of M(d) is not determined. The proof had one author pass and one separate internal review, which found no gap. No outside expert has checked it. The problem was still a pending proposal (issue #10150) when this was written.
