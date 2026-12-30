# Log

- 2026-12-29 20:40 UTC. Read the problem. No earlier answer is listed.
- 2026-12-29 20:41 to 20:48 UTC. Wrote an integral-equation solver for K. Searches over smooth convex tanks gave Re K > 0. Near-polygons with sides close to the characteristic directions gave smaller values.
- 2026-12-29 20:49 to 20:50 UTC. Scan of right triangles with tilted legs. Re K falls towards zero as the tilt falls to 1e-11. The first solver fails for very small corner widths.
- 2026-12-29 20:51 to 20:52 UTC. New solver with local charts. Re K = -0.015827706 at tilt 1e-14. A six-sided variant with smallest offset 1e-8 gives -0.0122295. Numerical values, not yet a proof.
- 2026-12-29 20:53 UTC. Milder tanks (smallest offset 1e-7 to 1e-4) stayed positive in short searches. A first certificate test failed because the poles were badly placed.
- 2026-12-29 20:54 UTC. Certificate test with grid-adapted poles. Floating point bound Re K <= -0.0117. Rounded parameters give Re K = -0.012233577.

- 2026-12-29 21:07 UTC: Prior-work search done (papers, citing papers, theses, public issues, GitHub, Zenodo, personal pages). No public source gives a positively curved tank with a silent source. The closest source is the note of the proposer, with nonconvex examples. Some citation services did not answer.

- 2026-12-29 21:09 UTC. Work session started. Public issue search: no issue on this problem. Plan: symmetric three-bump tank, certificate with E(V) <= 2 Im K, interval Taylor models on cells.

- 2026-12-29 21:24 UTC. Certificates for three tanks and the uniform hyperbolicity check run. The containment test against 50-digit arithmetic found an error in the checker (both endpoints of an interval shared one array, so lower endpoints were overwritten). Fixed. All results were recomputed after the fix.

- 2026-12-29 21:29 UTC. After the fix the containment tests show no violation. An independent integral-equation solver and an independent computation of the period-3 orbits agree with the certified values. Second prior-work search done. Proof, README and result file written. No dead end needed a change of route.

- 2026-12-29 21:46 UTC. Revision after a review that found no fatal problem. (1) The figure of 360 deformations is now cited from the proposal text, not from the note. (2) The checker now traps floating point underflow in all majorant computations, and Section 6.4 says so. No underflow occurs. (3) The billiard code was reread line by line and split into two functions. A new test part compares its edge keys, image arcs and derivative bounds with 40 digit values at six parameters: 1440 comparisons, no violation. The text now says that the answer does not depend on claim 4. (4) The credit for the reduction moved to the top of the README. (5) No change was needed on the extreme size of the example, which the README already states. (6) Public issues, the proposal thread and the proposers' repository checked again: nothing new.
- A first version of the underflow trap also covered interval operations and stopped on a harmless step from zero to the smallest subnormal number. The trap was restricted to the plain floating point majorants.
- The checker was rerun: all claims and controls pass, the certified intervals are unchanged.
