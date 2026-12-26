# Log (UTC)
- 2026-12-25 19:31. Read the problem entry. No earlier solution and no review thread. Opened the two arXiv papers and the open-status page.
- 2026-12-25 19:33. A download without a time limit hung. Repeated it with limits. The list matches the git blob hash of the repository.
- 2026-12-25 19:36. Checked the list. 49,358 rows, all valid, all of rank 29, all pairwise inequivalent. Incidence runs from 29 to 384.
- 2026-12-25 19:37. Exact ridge enumeration for the 49,244 representatives with incidence at most 60. 3,727,032 ridges, no missing class.
- 2026-12-25 19:39. Plain double description hit a 105 second limit on incidence 61 to 100. Added an index to the adjacency test and wrote
  a recursive version with stabilisers.
- 2026-12-25 19:41. Dead end: starting the recursion from the most degenerate subface stalls. Fixed by seeding with adjacency sampling.
- 2026-12-25 19:43. Recursive and plain versions agree on a facet with incidence 80 (2,492 ridge orbits, 19,277 ridges).
- 2026-12-25 19:44. The 295 listed classes with an idle Bob setting equal the 175 known four by four classes, taken without party swap.
- 2026-12-25 19:44. First facet with incidence 104 closed. 2,191 ridge orbits, 102,460 ridges, no missing class.
- 2026-12-25 19:47. Second facet with incidence 104 closed. 3,921 ridge orbits, 91,756 ridges, no missing class.
- 2026-12-25 19:52. A faster canonical form gives the same orbit and ridge counts on two facets. CHSH facet restarted with larger batches.
- 2026-12-25 20:04. Repeated incidence 61 to 100 with a result line per facet. Closure confirmed for 49,329 of 49,358 orbits in total.
  29 orbits remain, among them positivity, CHSH and the orbit with incidence 160. No missing class in any completed run.
- 2026-12-25 23:04. Prior-work search. No public completeness proof and no missing facet found. The facet property of all rows and the
  no-signalling bypass are already public, so they are cited and not claimed as new.
- 2026-12-25 23:16. New recursive program with a bank of solved faces. It reproduces the earlier counts for indices 197, 4481 and 6, 10 to 20 times faster.
- 2026-12-25 23:23. Independent Python program: all 3,727,032 ridges of the 49,244 light representatives lead to listed orbits. Same total as the C++ run.
- 2026-12-25 23:23. Reciprocity of the ridge counts between orbits holds on 2,372,638 ordered pairs.
- 2026-12-25 23:25. Dead end: large single-thread double descriptions on subfaces with little symmetry stalled CHSH and index 2. Replaced by a size limit
  with a fall-back to recursion.
- 2026-12-25 23:29. Wrote a self-contained proof that every nonlocal vertex of the no-signalling polytope violates a CHSH facet, and of the two stopping rules.
- 2026-12-25 23:33. The four by four part of the list gives 36,391,264 facets, the published complete count.
- 2026-12-25 23:33. Repeated the prior-work search. No completeness proof found.
- 2026-12-25 23:48. 108 of the 113 heavy facets are closed. CHSH, index 2 and three facets with 96 vertices are running.
- 2026-12-26 00:40. All heavy facets other than CHSH and index 2 are closed. No missing class. The Python program agrees on every facet it has finished.
- 2026-12-26 01:15. The two heaviest facets are slow by plain recursion. Proved a separation rule (section 5.6 of the proof) that removes most of the work.
  It reproduces the earlier counts on indices 370, 4481 and 5.
- 2026-12-26 01:52. Restarted CHSH and index 2 with a faster program that uses this rule, a faster exact rank test and saved faces.
- 2026-12-26 01:59. First full run of the checker on the 111 closed heavy facets. Claims 1 and 2 pass.
- 2026-12-26 02:03. Repeated the public issue search (no issue) and the prior-work search (two web searches). No completeness proof found.
- 2026-12-26 02:04. Started detached: the enumeration for CHSH and index 2, followed by the Python cross-checks. Everything else is written up.
- 2026-12-26 07:06. CHSH closed by the first program with the separation rule. 276,383 ridge orbits, 843,038,852 ridges, no missing class. Index 2 hit the time limit
  with 12 heavy subfaces left.
- 2026-12-26 08:23. Proved the vertex rule (Lemma 7). With it the subfaces with at least 128 vertices of index 2 need not be processed.
- 2026-12-26 09:05. CHSH closed again with the vertex rule, in 2,071 seconds instead of 18,958 seconds, with the same ridge orbits.
- 2026-12-26 09:19. Index 2 closed. 221,871 ridge orbits, 14,121,120 ridges, no missing class. So the list is complete.
- 2026-12-26 09:27. Two test runs of the checker had failed claim 5, because a negative control changed a count that is not tested. The control was corrected.
- 2026-12-26 09:28. Repeated the public issue search and the prior-work search. No issue and no completeness proof found.
- 2026-12-26 09:32. Final run of the checker. All claims pass, 380 seconds on one core.
- 2026-12-26 10:05. The Python program has finished all 111 heavy facets other than CHSH and index 2. Same ridge counts as the C++ program for each. Python runs on
  CHSH and index 2 were stopped early because they were too slow.
- 2026-12-26 10:06. Final public issue search: no issue. Deliverables complete.
- 2026-12-26 10:24. Started a revision after the report on this folder. Main point: rows 1 and 2 rested on one C++ program, and the stored files did not contain their ridges.
- 2026-12-26 10:34. The Python program was tried again on row 2 with 20 processes. Too slow, stopped. The second program finds the stored lists of rows 370 and 4481 complete.
- 2026-12-26 10:37. Deleting one of the ridge orbits of row 370 gave an error in 12 of 21 finished cases and none in the other 9. In these 9 cases the deleted facet has a neighbour that counts as processed, so
  the hypothesis of the lemmas does not hold. The reciprocity test covers this case. The right control hides an orbit whose neighbours are all in H.
- 2026-12-26 10:43. All 498,254 ridge orbits of rows 1 and 2 are now stored in `rows_1_2.npz`.
- 2026-12-26 10:45. Dead end: a rule with edges in the place of vertices in Lemma 7 leaves out no further subface of row 2.
- 2026-12-26 10:50. Started the second program (`src/sets.cpp`) on row 2, and the first program on row 2 again without a start set. With orbit 4860 hidden and its neighbours in H, the second program stops with an error on rows 4 and 406.
- 2026-12-26 10:55. A test run of the new checker failed claim 5. A new negative control permuted Bob's settings in a ridge where this changes nothing. The control now exchanges 2,000 relabelings.
- 2026-12-26 11:06. The corrected checker passes all claims, 289 seconds on two cores.
- 2026-12-26 11:10. The second program has finished row 2 in 1,673 seconds: the 221,871 stored ridge orbits (14,121,120 ridges) are all ridges. Started it on row 1.
- 2026-12-26 11:13. With orbit 834 hidden and its neighbours in H, the second program stops with an error on rows 6, 19 and 277.
- 2026-12-26 11:15. Final run of the checker on one core, 453 seconds. All five claims pass and the four negative controls are rejected.
- 2026-12-26 11:19. Texts updated: claims 3 and 5, condition of Lemma 7 for row 2, command lines, sources. Public issue search: no issue. The second program on CHSH and the first program on row 2 without a start set were still running.
- 2026-12-26 11:34. The first program has finished row 2 without a start set in 2,629 seconds. 221,871 ridge orbits, 14,121,120 ridges, no missing class.
- 2026-12-26 12:41. The second program has finished CHSH in 5,516 seconds: the 276,383 stored ridge orbits (843,038,852 ridges) are all ridges. No run is left open.
- 2026-12-26 13:21. Second report read. It found no mathematical error. It asked for the finished CHSH run, the absent logs, a correct description of the older program and a citation.
- 2026-12-26 13:22. Compared the two results for row 2 as vertex sets up to the stabiliser: the same 221,871 orbits. Listed the results of the Python programs for 111 rows: no difference.
- 2026-12-26 13:23. Texts completed, claim 3 names only what the checker tests, arXiv math/0702239 cited for Lemma 2(a). Checker started again.
- 2026-12-26 13:27. Final run of the checker, 273 seconds with 4 processes (the version before, with the same tests, took 453 seconds on one core). All five claims pass and the four negative controls are rejected. Public issue search and a fresh web search: nothing on this scenario. Deliverables complete.
- 2026-12-26 14:13. Third report read. No mathematical error, seven smaller points.
- 2026-12-26 14:16. Added an optional mode to the checker that enumerates heavy facets again by plain double description of the whole facet, and an option of the second program that switches the separation rule off.
- 2026-12-26 14:20. Replaced the inner loop of the second program by an equivalent faster one. Same counters as before on row 370 with one thread. Started row 2 without the separation rule.
- 2026-12-26 14:50. Added the command lines for the other 111 heavy rows. The runs go on: row 2 without the rule (23 subfaces left), then new runs of the shipped programs.
- 2026-12-26 16:14. Row 2 closed without the separation rule in 6,986 seconds. The same 221,871 ridge orbits. So row 2 rests only on the vertex rule.
- 2026-12-26 16:34. The version of the first program in this folder has finished all 111 other heavy facets in 1,204 seconds with 16 threads. No difference to the stored table.
- 2026-12-26 18:21. The second program in this folder has closed row 2 in 1,214 seconds and CHSH in 5,214 seconds, with 20 threads and the separation rule. Plain double description has finished 92 of the 111 facets, no difference. The other 19 were stopped.
- 2026-12-26 18:23. The optional mode of the checker now takes a time budget and starts with the facets with few ridges, because two facets with 64 and 76 vertices were not finished in four hours.
- 2026-12-26 18:26. Without the separation rule each of the 286 single deletions in row 370 gives an error. The five runs with a hidden orbit give an error again.
- 2026-12-26 18:27. Final run of the checker, 275 seconds with 4 processes. All five claims pass and the four negative controls are rejected. Wording of claims 4 and 5 made precise. Public issue search: no issue. Deliverables complete.
