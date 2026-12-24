# Growth of Green function moments in a pure point phase of the 3D dipolar Anderson model (partial result)

**The question (pure point spectrum for all small coupling, or not) is not settled here.** What is proved is a necessary condition for a pure point phase, at every non-zero coupling.

## Result

Let H = V + lambda T on l^2(Z^3), V i.i.d. uniform on [-1,1], T the dipolar convolution K(n) = (|n|^2 - 3 n_3^2)/|n|^5, lambda any non-zero real number. G_z is the resolvent (H - z)^-1.
Suppose that H has pure point spectrum almost surely. Take the fractional moments of R^3 |G_z(0,y)| of order s in (0,1), averaged over y in an explicit box A_R at distance R = 2^k and over the energy, at Im z = 2^(-4m).
For large m and all k between a constant k_0 and m, except at most C m^(3/4) of them, these moments are at least exp(-s C) m^(a s) - 1, and the mean of log^+(R^3 |G_z(0,y)|) is at least a log m - C.
Here a > 0, C and k_0 depend only on lambda. They are not effective, so no numerical value can be given. So in a pure point phase the moments of G exceed the order |y|^(-3s) of the hopping by an unbounded factor.

In particular the usual proof of localization by a fractional-moment bound with the decay of the hopping itself, E|G_z(0,y)|^s <= C |y|^(-3s) uniformly in z, cannot work at r = d = 3. That bound is not summable in y at r = d, so the standard criterion did not apply to it before either. The new content is that the bound and pure point spectrum exclude each other.
**This is not a route to delocalization.** The bound is expected to fail at every coupling, in every phase. For y = (R,0,0) the sum of R^3 |K(w) K(y-w)| over w (in the box [-2R,3R] x [-2R,2R]^2) is 30.0, 43.0, 56.4 and 69.8 for R = 4, 8, 16 and 32. It grows like 19 log R. The second-order term of R^3 G(0,y) in lambda is a sum of independent heavy-tailed terms with these weights, so already chains of three sites are expected to give moments of order s a factor (log R)^s, in every phase. This is a heuristic, because higher orders are not controlled.

Why s < 1: for an isolated pair of sites with coupling t the moments with s < 1 are at most t^s/(1-s)^2, uniformly in z. So the growth above cannot come from isolated pairs. Chains of three sites are the first candidates (see above).
At exponent one the picture is different. The mean total variation of the spectral measure mu_0y (the eigenfunction correlator) is about 2t(log(2/t) - 1) for an isolated pair. It carries a factor log|y| that has nothing to do with the spectral type.
So a bound of order |y|^-3 on the correlator is not expected to hold at any coupling, and the correlator form of the theorem (Remark 12) does not separate phases.

## Claims

1. Theorem 1 with Corollaries 2 and 3: the growth of the logarithmic mean and of the fractional moments in a pure point phase, and the exclusion of the fractional-moment bound of the order of the hopping there, for every non-zero lambda.
2. Kernel facts, and the lower bound for R^3 |G(0,y)| high above the axis for most y in A_R, uniformly in R (Lemmas 1 to 4).
3. One-site identities: c_y, w, W_y, b_y and u^(y) do not depend on V_y, and Im c_y = eta W_y (Lemma 5).
4. Resonance count: the sum over y of E|b_y| on the good event and in the window 2 eta M <= |b_y| <= delta is at most 40 M^2, uniformly in eta (Lemma 6).
5. Poisson inequality for log|G(0,y)|, and the square-root bound by the total variation of mu_0y (Section 6, Remark 12).
6. Isolated pair: the exact mean total variation has a logarithm, while moments with s < 1 and the logarithmic mean stay bounded (Lemma 11). For chains of three sites the kernel sum grows like log R (deterministic numbers).

All claims are proved in `proof.md`. `verify.py` tests claims 2 to 6 on exact or finite-size instances with negative controls. For claim 1 it only recomputes the constants. A program cannot check an infinite-volume theorem, so claim 1 rests on the written proof.
The proof was written by an AI agent. Three separate review sessions read it and found no broken step. The last two covered all parts line by line.

## Reproduce

`python3 -I verify.py` (needs numpy, takes well under one minute). Saved output: `check_output.txt`.

## Relation to earlier work

- Jiang and Shi (arXiv:2612.05335) prove localization for r > d with bounded density. In Remark 1.4 they conjecture that at r = d there is a model with bounded density for which it fails at arbitrarily small coupling. They prove nothing in that direction.
- The closest method is the resonant delocalization criterion of Aizenman and Warzel (arXiv:1412.3681, Theorem 3.2). It assumes lower bounds on tunnelling together with an upper bound.
  Here the lower bound is not assumed. It comes from subharmonicity of log|G(0,y)| in the energy, and only an upper bound remains as a hypothesis.
- The nearest lower bound on fractional moments is Theorem 4.4 of Hislop, Matos and Rojas-Molina (arXiv:2609.33084). It is unconditional and pointwise, of the order of the hopping to the power s, for hopping exponents above 2d at strong disorder.
  There the spectrum is pure point. The bound here is for r = d and every non-zero coupling. It is averaged, it assumes pure point spectrum, and it exceeds the order of the hopping by a factor that grows with the scale.

## What stays open

- The question itself, for every small lambda.
- Whether the averaged fractional moments of R^3 |G_z(0,y)| are bounded for some small lambda. The estimate above suggests that they are not, at any coupling. This is not proved.
- A pure point phase in which these moments grow at least like a small power of log R is not excluded.
