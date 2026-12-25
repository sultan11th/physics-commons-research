# Log

- 2026-12-25 22:36 UTC. Read the problem entry. No earlier issue names this problem.
- 2026-12-25 22:40 UTC. Opened the sources. Found the open statement in arXiv:1912.01575, Remark 5. Four web searches found no newer answer.
- 2026-12-25 22:40 UTC. Construction found for d >= 3: approximation by conjugation with two independent resonances per step. First numerical test passed.
- 2026-12-25 22:41 UTC. Second test, on real orbits of a one-step Hamiltonian, passed after an unused import was removed.
- Dead end: "every orbit leaves the neighbourhood" cannot hold, by continuity. Replaced by "leaves or comes close to T0".
- Dead end: the entire map does not move the zero-energy tori when d = 2. The smooth class still works there with a cut-off.
- 2026-12-25 22:42 UTC. Decision and hand-over notes written.
- 2026-12-25 23:04 UTC. Prior-work search done. No public answer found for the analytic case d >= 3 or the smooth case d = 2. New neighbouring preprint arXiv:2612.20770 (Diophantine, not isolated). Public issue search: 0 issues.
- 2026-12-25 23:04 UTC. Session started. Public issue search: 0 issues name this problem.
- 2026-12-25 23:06 UTC. Proof re-derived. Strengthened to a residual set of ω and to "every compact invariant set contains T0". Two web searches: no earlier answer.
- 2026-12-25 23:12 UTC. Checker written. The first run failed in claim 4 (the test used a far too long flow time and lost accuracy). Fixed with the time from the proof. The energy test in claim 5 selected no orbit and got a sharper bound. All claims pass.
- Dead end: real-analytic d = 2. A useful block would give an automorphism of (C*)^2 that does not preserve the logarithmic form up to sign, and it is conjectured that none exists.
- 2026-12-25 23:14 UTC. Proof written and reread line by line. Two more web searches and the public issue search (0 issues) found no earlier answer. Deliverables final.
- 2026-12-25 23:28 UTC. The report on this folder found no gap and listed six minor points. All are fixed: the README says the method is standard, the running time is corrected (measured 10 seconds), the use of a rational number below 2π is justified, Bounemoura's Questions 1 and 3 are quoted, the size of the finite stages is stated, and the frequency set is compared with condition (4.6) of Farré and Fayad.
- 2026-12-25 23:28 UTC. Checker rerun after the edits (a comment, the header and extra printed sizes in claim 3): all five claims pass, exit 0. Public issue search: 0 issues.
