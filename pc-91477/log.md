# Log

- 2026-12-30 00:55 UTC. Read the problem. No earlier answer was listed.
- 2026-12-30 00:59 UTC. Computed the phase function at complex phase for five parameter pairs. It grows and gains zeros near imaginary part pi/2.
- 2026-12-30 01:00 UTC. Tested the matrix limit, the lower bound on the imaginary axis and the recessive solution for three pairs. All agree with the planned proof.
- 2026-12-30 01:01 UTC. Wrote the plan. The proof is a sketch at this point and its uniform estimates are not written out.
- 2026-12-30 01:50 UTC. Finished the prior-work search. No public source settles the question. The continuation idea is known for scalar Poincaré equations.
- 2026-12-30 02:04 UTC. Wrote the full proof. The sharp growth law replaces the plain unboundedness statement.
- 2026-12-30 02:11 UTC. Growth data: a plain quadratic fit gives 1.09 to 1.26 times 1/(4h) and misses a 20 percent band set in advance. With the L log L correction suggested by the scale |s| of order L/delta it gives 0.98 to 1.13. Fixed the criterion (corrected fit, L>4, within 15 percent) and then started two new parameter pairs as a test.
- 2026-12-30 02:11 UTC. An early version of the identity check skipped points where the determinant underflowed. Rewrote it without underflow and with finiteness tests. A first moment run lost all digits at order 300 with 80 digits, so it now uses 260 digits and compares with 320.
- 2026-12-30 02:12 UTC. Two new parameter pairs for the growth fit gave 1.003 and 1.087, inside the band fixed before the run.
- 2026-12-30 02:12 UTC. Repeated the public issue search, the citation search and three web searches. Nothing settles the question. The citation list of 2208.06848 could not be fetched this time.
- 2026-12-30 02:14 UTC. Ran the full checker, all six claims pass. Wrote README.md and result.json.
- 2026-12-30 02:14 UTC. Last reading of the proof. Made one step of Lemma 3 explicit. Finished.
- 2026-12-30 02:29 UTC. Started the corrections after an independent reading. It found no fatal problem and listed eight smaller points. Several entries above had been written together at 02:14. Their times are now taken from the time stamps of the files they describe, to the minute.
- 2026-12-30 02:30 UTC. Checked the accuracy of the stored growth data. With 20 phases and the old top scale, both the phase sampling and the truncation caused errors, of either sign. The earlier description as a slight underestimate was wrong. Started a new table with 96 phases and a higher top scale, and a dense table with 1200 phases at 18 rows.
- 2026-12-30 02:30 UTC. Repeated the public issue search and looked at the proposal thread and the repository of the note. No change. Read Remark 3.2 of arXiv:1912.09897 and added it as background that does not apply.
- 2026-12-30 02:39 UTC. The new table replaces the old one. Old values were off by up to about 1.0 in log G. Because the new table stopped at a larger delta, one pair (0.5, 0.5) had 7 rows with L>4 and the criterion needs 8, so claim 4 failed. Kept the criterion and computed the next row of that pair.
- 2026-12-30 02:41 UTC. Full checker run. All six claims pass. The corrected fits lie between 0.99 and 1.10 at five pairs.
- 2026-12-30 02:42 UTC. Updated README.md, proof.md (two remarks, no change in the argument), result.json and sources.md. Finished.
