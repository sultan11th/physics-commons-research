# Slow escape in every direct tract

**Result.** Let D be any direct tract of f with boundary value R (D an unbounded domain with unbounded complement, f holomorphic in D and continuous on
the closure, |f| = R on the boundary, |f| > R in D). For every positive sequence a_n -> infinity there is z in D with f^n(z) in D for all n,
f^n(z) -> infinity, and |f^n(z)| <= a_n for all large n. There is no extra hypothesis. This answers Question 5.15 of the survey "The escaping set in
transcendental dynamics" (arXiv 2507.11370) with yes. The survey says: "This question is open also for tracts of entire functions."

## Claims

1. (Theorem 1) The statement above, for every direct tract.
2. (Theorem 2, a Schottky theorem for tracts) If f omits w_1, w_2 on D cut with a disc B(z_0, rho), |w_1| >= C_0 R, |w_2| >= (3/2)|w_1|, and B(z_0, rho/4) meets the
   complement of D, then |f| <= C_5 |w_2| on D cut with B(z_0, rho/4). The constants are absolute.
3. (Lemma 5) If the circle |z| = e^s lies in D and encloses a point outside D, then D cut with {a <= log|z| <= s} covers every w with
   max of |f| on |z| = e^a < |w| < min of |f| on |z| = e^s, with no exception.
4. (Lemma 8) The ordering of the levels in the gap case persists for all steps.
5. (Lemma 1, a tool, not claimed as new) Bounds for the hyperbolic density of the plane minus {1, lambda}, uniform in lambda. The underlying lower bound for the plane minus {0, 1},
   with the sharp constant Gamma(1/4)^4/(4 pi^2) = 4.37687..., is due to Hempel (1979) and Jenkins (1981).

The proofs are in `proof.md`. The program only illustrates. No program can test claim 1, which is about all tracts. A line `CLAIM 1: PASS` means that finite slow orbits were computed in three
explicit tracts. One of them belongs to a function with two tracts and contains a critical point. There the orbit stays in the chosen tract, which the theorem of Rippon and Stallard for the
whole plane does not give. The other lines report tests of the inequalities, with negative controls. The result rests on the written proof.

## Idea

- A piece of D near its complement on which |f| is large covers all targets except possibly one (from claim 2). The proof of claim 2 lifts f to the half plane, compares area and
  length there (holes of D only help), and uses a length-area argument.
- If from every such piece one can go on to a later one, loops and forward steps give a slow orbit.
- If not, the complement of D sits in clusters separated by very long annuli. Then claim 3 gives full coverings from cluster to cluster, and claim 2 gives the way back.

## Reproduce

`python3 -I verify.py` (about one minute or less, one core, exit code 0). `python3 -I verify.py 2` runs one check. Output: `check_output.txt`.

## Earlier work and what is new

- J. Waterman, Slow escape in tracts, arXiv 1809.01068: Theorem 1.1 and 1.2 for logarithmic tracts, Theorem 1.3 for tracts of entire functions with bounded geometry with respect to
  harmonic measure. This is the closest earlier result. New here: no condition on the tract, and f need not be entire.
- P. Rippon and G. Stallard, arXiv 0812.2410: slow points for all transcendental meromorphic functions, with no control of the tract.
- Z. Xuan and J. Zheng (2015), Theorem 5.1: slow escape for one explicit family with a Baker domain. It is not a statement on general tracts.
  (We read all nine pages of the PDF from the publisher's site.)
- J. Waterman's thesis (2020) could not be opened (HTTP 403, tried again on 2026-12-25). The 2025 survey is later, names only Theorem 1.3 above as partial progress and lists the question as
  open. A small risk remains.

## What stays open

Nothing of the stated question. Not treated: two-sided control (|f^n(z)| comparable to a_n), and good constants in claim 2.
