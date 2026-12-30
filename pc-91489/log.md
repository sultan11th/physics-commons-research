# Log

Note on the times: the entries of 03:40:16 and of 06:38:16 were written in two batches after the steps were done. Their common time is the time of writing, not the time of each step. The order of the steps is right.

- Wed Dec 30 03:40:16 UTC 2026. Read the problem and the note. Reduced the question to shortest loops on the unit sphere outside three caps.
- Wed Dec 30 03:40:16 UTC 2026. Wrote an enumerator of stationary loops. It lists all contact words for each cap radius R and arc radius t and solves the area equation. Non-rigorous double precision.
- Wed Dec 30 03:40:16 UTC 2026. Scan of R from 30 to 60 degrees. One symmetry orbit wins at every scanned R. Its word changes near 57.08 and 58.08 degrees, and no jump of the slope is seen. The value near R = 60 agrees with the published L(d_0).
- Wed Dec 30 03:40:16 UTC 2026. Dead end avoided. The first scan missed the winning root near R = 30 because the grid was too coarse near t = 90 degrees. A zoom at R = 30.001, 30.01 and 30.26 found it.
- Wed Dec 30 03:40:16 UTC 2026. Added extra full turns around a cap. They give no better loop at the scanned radii.
- Wed Dec 30 06:12:27 UTC 2026. Prior-work search done. No public source answers the question. Closest are the posing note (slope test) and Hu, Prandini and Sastry 2003 (minimum separation, momentum not constrained).
- Wed Dec 30 06:38:16 UTC 2026. Found closed formulas for length and area of every contact pattern in the two angles R and t. A new enumeration with them agrees with the earlier one.
- Wed Dec 30 06:38:16 UTC 2026. Proved by hand that the area defect is strictly monotone along the chain of three patterns. This gives one root for each R.
- Wed Dec 30 06:38:16 UTC 2026. First interval search was too slow. It spent its time on boxes near R = t = 60 degrees, where a triangle degenerates. A second form of the same linear expressions and an early stop per box solved this.
- Wed Dec 30 06:38:16 UTC 2026. Self-check found four gaps in the checker, all fixed: rounding of R+t, a travel rule that fails at t = 60 degrees, SL loops with t above 60 degrees whose circle could enclose a cap, and a missing test of the vectorized sine.
- Wed Dec 30 06:38:16 UTC 2026. Independent tests: random curves in space, collision lemmas, signs at random points, polygon minimization. The first version of the polygon test accepted edges that jump over a cap. After a filter for this the results agree with F.
- Wed Dec 30 06:38:16 UTC 2026. Repeated the search for prior work (public issue search, papers citing dg-ga/9510005, three web searches). Nothing answers the question.
- Wed Dec 30 06:38:16 UTC 2026. Wrote the proof, the summary and the final checker run.
- Wed Dec 30 07:02:49 UTC 2026. Revision after a report on the first version. The report found no gap in the proof and listed six small points. The entries below were written together after the changes.
- Wed Dec 30 07:02:49 UTC 2026. Proof, Lemma 6: the sentence on how the arcs in the other direction arise was wrong. A reflection in a vertical plane with reversal maps the row it was applied to into itself. The table now lists all arcs, and the proof uses reflection in the equator with reversal. The formulas and the program were right and did not change. The arcs of SS, SL and aba are now named explicitly.
- Wed Dec 30 07:02:49 UTC 2026. Checker: decimal end points of the printed intervals are widened to intervals around the exact decimals. New run: all claims pass, all printed values as before.
- Wed Dec 30 07:02:49 UTC 2026. Polygon test: edge midpoints are now constrained, and an edge may enter a cap by at most 0.05 degrees. Random starts at the final radius mostly failed for R of 56 and more (dead end). Raising the radius in steps solved this. The new polygons are not shorter than F, except by 0.00004 at R = 32.
- Wed Dec 30 07:02:49 UTC 2026. Sources: exact file links for three papers of Hu and Sastry with coauthors. The files at these links are identical to the copies that were read.
- Wed Dec 30 07:02:49 UTC 2026. Assumption on the library functions added to the claim text.
- Wed Dec 30 07:02:49 UTC 2026. The problem was accepted as PC-91489 (comment of 06:50:10 UTC in issue 14414). The question is unchanged. The public issue search finds nothing under either number, and the proposers' repository still has one commit.
