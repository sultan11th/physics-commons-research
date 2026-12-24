# Log (times in UTC)

- 2026-12-23 22:48. Read the problem entry and its review thread. No earlier solution is listed.
- 2026-12-23 22:51. Read the full proposal. Two web searches for a proof at the critical exponent. None found.
- 2026-12-23 22:52. Opened arXiv:2612.05335 and located the conjecture in Remark 1.4. First numerical probe in open boxes of side 8 and 12.
  The effective hopping between two sites does not fall below the bare r^-3 hopping.
- 2026-12-23 22:54. Second probe at complex energy. The identities hold to rounding error. The ratio E[q^2/W] stays between 1.0 and 1.5.
- Dead end: a route by uniform integrability of eigenvector charges. Rare states with large charge could not be excluded directly.
  The analytic-function argument avoids this, but leaves one open step on intermediate length scales.
- 2026-12-23 22:55. Plan written. One open step remains in the best route.
- 2026-12-23 23:42. Prior-work search finished (arXiv, Zenodo, GitHub, web, public issue search). No proof or disproof at r = d found.
  Closest method: the resonant delocalization criterion of arXiv:1412.3681, Theorem 3.2. It was not found applied to r^-d hopping on Z^d.
  Its two-site bound (Lemma 3.5) may supply the pair estimate in the second-moment route. The tunnelling bounds remain open.
- 2026-12-24 00:10 UTC. Started. Reworked the best route of the plan on paper, reduced its open step to a bound on harmonic measure of exits.
- 2026-12-24 00:19 UTC. New main function chosen: the rescaled off-diagonal Green function of two good sites. One estimate at intermediate heights is missing.
- 2026-12-24 00:24 UTC. A conditional theorem works: the natural upper bound on Green function moments forces continuous spectrum. The upper bound itself is not proved.
- 2026-12-24 00:31 UTC. Routes tried for the full question and where they stop. (1) Smoothed charges with analyticity: the cost of leaving the good energy region has no bound with a rate.
  (2) Rescaled Green function of two good sites: no upper bound at heights between R^-3 and 1. (3) Dimension count for macroscopic charge vectors: the short-hop part of the current is not controlled.
- 2026-12-24 00:31 UTC. Proved instead: pure point spectrum forces correlators larger than |y|^-3. A gap for sites with self-energy outside [-1,1] was found and closed. Checker passes all six claims.
  The first run of the checker failed claim 3, because the test parameters produced no event to test. The parameters were changed (smaller coupling, larger M). The lemma was not changed.
- 2026-12-24 00:32 UTC. Last look at the full question gave no new step. Public issue search repeated: no other submission. Deliverables final.
- 2026-12-24 00:50 UTC. Revision after the report. The proof of Theorem 1 was found correct, but the headline was wrong in emphasis. The correlator has a factor log|y| already for an isolated pair of sites, so the old criterion
  (correlator of order |y|^-3) is not expected to hold at any coupling. The stated result is now Theorem 1 with fractional moments of order s below 1. The old criterion was replaced by the fractional-moment one, and the correlator form became Remark 12.
  Added: Lemma 11 (isolated pair), a proof of the Poisson inequality, a remark on general sets in Lemma 9, the comparison with arXiv:2609.33084, Theorem 4.4, and a warning that the new hypothesis is not known to hold either.
  Notation cleaned (K is only the kernel, m is the largest scale index). Checker renumbered, claim 6 is new. All six claims pass. Public issue search repeated: no other submission.
- 2026-12-24 01:30 UTC. Text repaired after the second review: Theorem 1 and Corollary 2 are the headline, Corollary 3 is no longer offered as a route to delocalization, the estimate for chains of three sites was added with numbers in the checker, and the constants are marked as not effective.
- 2026-12-24 01:41 UTC. A third review read the whole proof, found no broken step and confirmed the numbers for chains of three sites with its own computation. Its small wording points were applied.
- 2026-12-24 08:46 UTC. The formulas in proof.md and README.md are written in a form that GitHub displays correctly. Only the notation of the formulas changed, not the text or the mathematics.
