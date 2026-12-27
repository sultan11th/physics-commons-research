# The CMB dust ambiguity exponent exists and equals 0.948640236398...

**Result.** For the bands of the question, X = [1,6] and B = [1/8,1/5], the limit of log Ω(ε)/log ε as ε → 0 exists. Its value is

a = F(φ,κ)/K(κ), with 0.94864023639844292136 < a < 0.94864023639844292137,

sin²φ = (4π²+b0²x0²)/(4π²+b1²x0²), κ² = (4π²+b1²x0²)(4π²+b0²x1²)/((4π²+b1²x1²)(4π²+b0²x0²)), x0=1, x1=6, b0=1/8, b1=1/5.

Here F and K are the incomplete and complete elliptic integrals of the first kind with modulus κ. The number a is the harmonic measure at x² = 0 of the frequency band [1,36] (variable x²) in the plane cut along this band and along the first pole band [-(16π)², -(10π)²] of the dust kernel.

The proof gives more. There are constants C and p with ε^a/(C log(1/ε)^p) ≤ Ω(ε) ≤ C log(1/ε)^p ε^a for all small ε. It holds for every pair of bands X=[x0,x1], B=[b0,b1] with x0·b1 < 2π and x1·b0 < 2π.

## Claims

1. The number a has the closed form above, and its enclosure is certified in integer interval arithmetic.
2. Let ω be the two-slit harmonic measure and σ* < 0 the point defined in section 3. The level sets {ω ≥ c} are convex for ω(σ*) < c < 1. For ω(σ*) < c ≤ a they are stable under s → s/n², and the sets {ω ≤ c} are stable under z → n²z (Lemmas 1 to 3).
3. Upper bound: Ω(ε) ≤ C log(1/ε)^p ε^a (section 5).
4. Lower bound: Ω(ε) ≥ ε^a/(C log(1/ε)^p) (section 6).
5. The limit exists and equals a. This settles the question as stated.

**What the program does and does not establish.** For claim 1 the program is a certificate. Claims 2 to 5 are proved in `proof.md`, and a PASS line for them is not a machine proof. For claims 2 to 4 it means that the identities and the exponent algebra used in the proof were checked, and that signs and dilations were tested on samples. For claim 5 it means that explicit mixtures and filters on grids, down to ε = 1e-60, are consistent with a.

**Strength of the numerics.** Runs of a least-squares version down to ε = 1e-300 (`runs/l2_deep.log`) support the formula for X=[3,6], B=[1/2,9/10], where they exclude the value for a slit along the whole ray (0.692 against 0.666). For the bands of the question the slopes vary by a few thousandths and do not separate a = 0.94864 reliably from nearby values such as 0.94462. There the claim rests on the proof.

## Reproduce

`python3 -I verify.py` (needs mpmath and sympy, about half a minute on one core). It exits with 0 only if all five claims pass. The saved output is `check_output.txt`. The folder `src/` has two exploratory programs (`l2.py` also needs gmpy2), and `runs/` has their output.

## Meaning for the physical question

If dust mixtures along the line of sight are unrestricted, improving the spectral precision by a factor 10 shrinks the hidden CMB change by a factor of about 10^a ≈ 8.9 in the limit of small errors, up to logarithmic corrections. For a fixed number of dust layers the proposal note gives an ambiguity O(ε), so a factor 10. The loss is small, and it comes only from the first pole band of the dust kernel. This refers to the idealized model of the question.

## What was known and what is new

- The proposal note proves 0.94458 < liminf ≤ limsup < 0.96172 and says that neither bound is known to be sharp.
- The closest earlier result is the solution of PC-90396 (issue #3557, extended in #3560). For the same type of kernel it shows that the first pole band alone sets the decay rate of the singular values, with a level-curve domain that is closed under the dilations. It has no target column and no ambiguity function.
- Known tools used: the two-constants theorem, Möbius inversion of the dilation sum (also in the note of issue #3415) and Hahn-Banach duality.
- New here: the existence and the exact value of the exponent for the CMB column, matching upper and lower bounds up to powers of log(1/ε), the convexity lemma that gives the dilation property for all bands with x0·b1 < 2π and x1·b0 < 2π, and a dual argument for the lower bound that needs no explicit construction of mixtures.

## What stays open

Nothing in the question as stated. The sharp power of log(1/ε), the leading constant, and bands that violate x0·b1 < 2π or x1·b0 < 2π are not treated.

The question was still a proposal under review (issue #10293, label needs-review) on 2026-12-27, with its text unchanged. The result refers to that text. If the text changes, the result must be compared with it again.
