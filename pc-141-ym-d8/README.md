# The submitted Yang-Mills perturbative reference equals conventional Landau-gauge MS-bar at every order

Problem PC-141, block YM-D8. Source: `yang-mills-group/OpenAI-YM-20261104`, commit `c1bb5a5566b2bad9d593980d470439f815895317`.

## Result

For every admitted gauge group, every fixed order, arity, finite input list, OPE output cutoff and separated shape, the submitted graph coefficients C^X_{n,k} and OPE coefficients equal those of conventional dimensional renormalization in Landau gauge, after the same conversion into scheme X. The conventional side is defined independently: massless propagators, D = 4 - 2e, Speer's analytic continuation of the parametric integrals, and minimal local pole counterterms.

The two sides take their limits in opposite order. The source subtracts poles with an infrared cut-off rho, sets e = 0, and then sends rho to infinity. The conventional calculation has no cut-off and sends e to 0 at the end. The proof shows that the order does not matter:

1. At fixed e != 0 the source kernels are the D-dimensional Feynman graphs with cut-off lines.
2. The flow in rho gives infrared bounds at fixed e != 0, so the limit rho to infinity exists on a small circle in the e-plane.
3. A Mellin expansion shows that this limit is the massless dimensionally regularized value. No other term can mix with it, since every other power of rho depends on e.
4. The maximum principle carries the convergence to e = 0. Finiteness and locality then fix the counterterms uniquely, so they are the MS-bar ones. Overlapping subtractions need no separate graph counting.

## Claims

1. The split radial closure rule of the source is D-dimensional Gaussian integration, with trace D, in every test sector. (Lemma 1, tested in sectors 0 to 3 at noninteger D.)
2. The line, vertex and sign rules of the source are the Landau-gauge Yang-Mills and ghost rules for the weight exp(-S). (Lemma 2, tested in exact arithmetic for SU(2).)
3. At every order the source counterterms, for the action and for each operator insertion, are the MS-bar counterterms, and the amputated kernels at nonexceptional momenta converge to the conventional ones. (Theorem A. The test covers two nested two-loop ghost graphs with the cut-off lines, not the full two-loop sum. They have the same poles as with massless lines. The full two-loop sum is computed exactly with massless lines only. It gives 95/96 and -35/32 in units of the squared adjoint Casimir and (g^2/16 pi^2)^2, in agreement with the published anomalous dimension.)
4. At every order the correlation coefficients at separated points agree, and with them C^X and the OPE coefficients. (Theorem B and Corollary, tested on the sector and convergence lemmas for random graphs, on the constant term of a two-loop pinned graph and on the order g^2 gluon correlation at finite rho.)
5. Two D-dimensional representatives of one operator that agree at D = 4 give MS-bar insertions that differ by constant finite coefficients. This treats evanescent terms. (Theorem C, tested on one one-loop example only.)

The all-order statements rest on the written proof in `proof.md`. The program tests consequences of them and does not prove them.

## Reproduce

`python3 -I verify.py` from inside this folder. It needs numpy, scipy, sympy and mpmath, runs about 50 seconds on one core, prints one line per claim and exits with 0 only if all pass. Each claim has a negative control. The saved output is `check_output.txt`.

## What the result relies on, and what stays open

* The proof uses definitions and theorems of the pinned Lean source, listed with file names in Section 1 of `proof.md`. They were read by hand, not recompiled, and the translation into flow equations is not machine checked. The whole result rests on this reading. Appendix A of `proof.md` quotes the Lean statements with full paths and line numbers so that it can be checked. The new argument is a written proof and is not formalized in Lean.
* Contact terms at coinciding points, exceptional momenta and on-shell limits are not covered. The block statement asks for separated shapes.
* The same D-dimensional representative of each operator is used on both sides. Claim 5 says what changes otherwise.
* The result does not derive Ward identities or a stress-tensor normalization. It shows that both sides have the same coefficients, so such identities hold on both sides or on neither.
* The test of the ghost loop signs covers two and three gluon legs. A test with four legs was too slow and is not claimed.

## Entry data asked for by the block

* Powers of the coupling: a graph with k operator insertions, with r_i legs at insertion i and bulk order n, has L = (n + sum r_i)/2 loops. For two insertions of tr F^2 the leading term has one loop, odd orders vanish, and the leading correction is of relative order g^2.
* Operator basis: the operator labels of the source (local monomials with fixed D-dimensional form). Mixing is by minimal pole counterterms among all local monomials of the same dimension.
* Convention: Landau gauge, D = 4 - 2e, trace D, factor (mu^2 exp(gamma_E)/(4 pi))^e for each explicit loop. The conversion into X is the one of the source, applied to both sides.
* Remainder: zero between the two sides at each order. At finite infrared length rho the difference is O(rho^(-1+eta)) for every eta > 0.
* Contact terms: not covered.

## Closest earlier statements

* The closest earlier statement is the group's informal manuscript (https://github.com/yang-mills-group/OpenAI-informal-20261115). Theorem 87.1 claims agreement with MS-bar at every order. Section 85.2 already states the equality of the two orders of limits: "For the separated physical correlations considered here, the two orders of limits agree." It says that "our results use exactly full-space DR integrations in the stated massless, separated convention" and that "specializing and taking the ordinary IR limit commute for these pinned products". It argues with power bounds on a small disc and Cauchy's integral. Propositions 7 and 8 and Steps 1 and 3 of Section 7 in `proof.md` re-derive that outline, and the idea is not claimed as new. The manuscript adds: "We don't claim results for arbitrary other prescriptions resolving that ambiguity". New here are the dictionary from the objects of the Lean source to Feynman graphs (Lemmas 1 and 2, Proposition 6), the proof that the infrared limit is Speer's analytic continuation (Lemmas 4, 4a and 5), the uniqueness argument that identifies all counterterms, the amputated kernels at nonexceptional momenta, and Theorem C.
* The group's assessment says that the all-order comparison with conventional dimensional renormalization "is not finished".
* The closest published theorem on the flow side is by Froeb, Holland and Hollands (arXiv:1511.09425): all-order bounds and Ward identities for composite operators in Yang-Mills theory, in a scheme fixed by the flow and without a comparison with MS-bar. Efremov, Guida and Kopper (arXiv:1704.06799), Sonoda (arXiv:hep-th/0612294) and Baldazzi, Percacci and Zambelli (arXiv:2009.03255) are compared in Section 12 of `proof.md`.
* Public issue #6433 withdrew an earlier all-order identification and calls it open. This result proves it.
* Public issue #7308 compares the source line with the Schwinger form of the Landau propagator exactly, with its infrared remainder, and proves all-order identities that assume a scheme conversion. Public issue #8892 computes a two-loop nested ghost self-energy and the infrared asymptotics of the source line. Its overlap with the two-loop test of claim 3 is acknowledged. Public issues #4998 and #6848 give one-loop results. #7308 and #8892 state that the all-order equivalence of the source subtraction with MS-bar is still open, and #4998 and #6848 do not claim it. None of these results is used in the proof.
