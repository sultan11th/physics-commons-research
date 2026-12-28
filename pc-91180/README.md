# The best deflection law for the half-space walk is a single deflection cosine

**Question (Physics Commons, issue 10629).** A particle enters a half-space with cosine density `2u`, makes exponential free paths, and is deflected at each collision by a cosine `t` drawn from one law `p` on `[-1,1]` with `p((-1,1))>0`, with a uniform azimuth. `V` is the exit cosine and `Z(p)=(3/4)(1/2+E_p[UV])`. Prove or disprove `inf_p Z(p)=inf_{-1<t<1} Z(delta_t)`.

**Answer.** The equality is true. The infimum is attained by one deflection cosine `t0`, `|t0+0.3823895894|<=1.12e-5`, and its value lies in `[0.7042258149, 0.7042258155]`. The only minimisers are `a delta_{t0}+(1-a) delta_1` with `0<a<=1`, which is the same motion because an atom at `1` does not deflect. The proof is computer assisted (`proof.md`).

**Dependency.** The existence and uniqueness of the transport solution and its identification with the walk are taken from the proposers' public repository DelicateNorman/milne-cone-minimum (commit 921ebfa, `proof.md`, sections 3 to 5). That text is not refereed, and `proof.md` here repeats its argument only as a sketch. The theorem depends on it.

## Claims

1. Local layer constants for nearly forward scattering: `q2+g+w2+t-gmin<=0.0100` and `gmin>=0.0400` (section 5).
2. `max_t J(delta_t)`, `J=1/4-Z/3`, lies in `[0.0152580615, 0.0152580617]`, and every maximiser is within `1.12e-5` of `-0.3823895894` (section 4).
3. A law whose forward part has size `tau>=7e-7` satisfies `Z(p)>min_t Z(delta_t)` (section 3).
4. A law whose forward part has size `0<=tau<=7e-7` satisfies `Z(p)>=min_t Z(delta_t)`, with equality only for the minimisers above (section 6).
5. The theorem (section 7).
6. Negative controls: two modified tests that must fail do fail.

Here the forward part is the restriction of `p` to `(0.999,1)`, and `tau` is the integral of `1-t` over it after a normalisation of the rest of `p`.

## Reproduce

`python3 -I verify.py` from this folder. It needs Python 3, numpy, and a platform where `numpy.longdouble` is the 80 bit extended format (x86-64 Linux, the program stops with an error elsewhere). It takes about 3 to 5 minutes on one core, prints one line per claim and exits with 0 only if all pass. The output is in `check_output.txt`.

**Arithmetic.** Claim 1 uses outward rounded interval arithmetic. Claims 2 to 4 do not. They are double precision evaluations with allowances for rounding and quadrature. Every allowance is derived in `proof.md`, section 8, in short:

* Legendre recurrences: a proved bound of the error growth (Lemma 8, and Lemma 8a for `(1-P_l(s))/(1-s)`).
* The quadrature that replaces the singular function `eps`: Gauss error on Bernstein ellipses (Lemma 9).
* Gauss rules: a posteriori bounds of nodes and weights (Lemma 10).
* Norms of exponential sums: operation counts and a bound for the stored exponentials (Lemma 11), times the norm of the sum of absolute values. Lower bounds use separate lower norms.
* The surface term: trace errors weighted with `|P_l|` at each node.
* Rows beyond the cut-off: the sharp Bernstein envelope of `P_l` at the point in question.

**Margins.** They are thin in places. Claim 2: `1.0e-10` and `7.2e-11` for the two ends of the interval, where the computed upper and lower bounds of the functional differ by `1.8e-11`, and `-5.8e-6` for point masses away from the optimal one. Claim 3: `0.0040 tau` at `tau=7e-7`. Claim 4: `0.0012 tau` near the optimal cosine and `4.1e-6` away from it. The margin `0.0012 tau` is what remains of about `0.011 tau` to `0.0125 tau` in the leading terms, so section 6 has little room.

Extra tests that are not part of the proof, with outputs in `runs/`:

* `python3 -I src/independent_tests.py SEED N` solves the transport problem for random laws with separate code.
* `python3 -I src/test_bounds.py verify.py` compares the bounding functions with 50 digit arithmetic.
* `python3 -I src/test_rounding.py verify.py PART`, `PART` one of `eps`, `rec`, `gauss`, `rest`, tests Lemmas 8 to 11 with 8a, the contour bounds of section 4.4 (g), the surface term, the two sided norms and three analytic constants with 50 to 80 digits.
* `python3 -I src/test_constants.py verify.py` compares 47 stored decimals of the checker with 50 digit values, each with the direction that the proof needs.
* `python3 -I src/test_directions.py verify.py 3100` compares the bounds of sections 3, 4 and 6 as coded with direct evaluation at random parameters. It is meant to find bounds that point the wrong way.
* `python3 -I src/test_algebra.py SEED COUNT` tests Lemmas 1 to 3 and inequality (6.2) in a model with finitely many directions, where they hold exactly.
* `python3 -I src/test_section6.py verify.py TAU N` evaluates the functional of section 6 directly. `N` has to resolve the layer. With `TAU=2e-5` and `N=2400` it does not, and the test then reports failures. With `N=3600` and `N=5200` it passes.
* `python3 -I src/compare_resolutions.py verify.py 3000 6000` compares two resolutions.

## What was known and what is new

The closest earlier result is the proposers' public repository DelicateNorman/milne-cone-minimum (commit 921ebfa). It proves `0.704220<inf_p Z<=min_t Z(delta_t)<0.7042294` and excludes laws without mass in `(-0.40,-0.36)`. Whether the two infima are equal was left open there.

Used from it: the existence and identification of the transport solution (its sections 3 to 5), the variational upper bound of `J` with its exact quadratic remainder (section 9), and the principle that one even trial function bounds all mixtures by convexity (section 10).

New here: the equality, the uniqueness of the minimiser, and an enclosure of the minimum of width below `1e-9`. The tools that are new to the best of the search made are the exact expansion around the best cone (Lemma 2), the removal of the singular part, and the treatment of nearly forward scattering (sections 5 and 6).

## What stays open

Nothing in the stated question. The proof relies on floating point computations with derived rounding allowances. It is not interval arithmetic throughout and not a formal proof in a proof assistant.
