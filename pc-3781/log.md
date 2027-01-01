# Log (UTC)
- 2026-12-25 03:06 Read the problem entry. The public issue search shows no earlier issue on this problem.
- 2026-12-25 03:07 to 03:11 Read the source paper. Derived a two-patch swap argument. It reduces the question to norm drops between tower states.
- 2026-12-25 03:11 to 03:14 Exact packing counts on tori L = 5 to 18.
- 2026-12-25 03:15 Cylinder walls: minimal cost and entropy. Some minimal walls for L = 1 mod 5 have entropy 0.4812 per row.
- 2026-12-25 03:16 to 03:22 Counts near maximal packing up to L = 26 with a second code. L = 23 at 39 vacancies timed out.
- 2026-12-25 03:23 Printed optimal packings for L = 16, 22, 24. Checked the full-patch swap identity on L = 10 with no violation.
  The forced-tile variant had no test case at that size.
- Dead end: truncation at range R with nilpotent commutators loses exp(C R^2 log L) against exp(-mu R).
- 2026-12-25 03:24 Triage finished. Decision: attempt a full proof.
- 2027-01-01 07:21 Prior-work search finished. Issue #7460 covers all levels except the top O(L log L). Issue #14006 covers all levels under a bound on support size. The top window for unrestricted supports was not found in any public source.
- 2027-01-01 07:25 to 08:06 Studied the top levels. Exact minima: no packing with 39 or fewer vacancies at L=28 and with 41 or fewer at L=29, minimum 44 at L=27.
  Numerical study of wall tensions and of networks of walls. It suggests leading costs L, 5L/3, 5L/3, 2L for L = 1, 2, 3, 4 mod 5. Not proved and not used.
- Dead end: lower bounds for the vacancy number from straight closed lines and from theta graphs give at most about 1.48 per unit length for L = 2 mod 5 and 1.05 for L = 3 mod 5. They do not reach 5/3.
- 2027-01-01 08:07 to 08:14 Stopped two long searches (L=34 and a tilted torus) before they finished. No result from them is used.
- 2027-01-01 08:22 Found that the swap identity holds around one covered site at every density. Checked that a covered 5x5 box has exactly ten tilings.
- 2027-01-01 08:28 Wrote the full proof: ratios of packing numbers, bounded number of exceptional levels, local gap formula.
- 2027-01-01 08:30 Checker written and passed. Public issue search and web searches repeated, nothing stronger found.
- 2027-01-01 08:33 Explicit packings with at most 2L+C vacancies. The threshold improved from mu >= 24 to mu >= 12, and mu >= 6 for L = 1 mod 5.
- Dead end: no argument was found that removes the exceptional levels for L = 1, 2, 3, 4 mod 5 and small mu. It would need the exact structure of the densest packings.
- 2027-01-01 08:35 Read the proof again line by line with the edge cases (p = 0, s = 1, 5 dividing L, L = 1 and 2 mod 5). Final run of the checker.
- 2027-01-01 08:46 Corrections after an independent review, which found no gap in the proof. The README now says "square root of a ratio" for the second difference. Lemma 11 now explains why the constant
  at the wall crossing depends only on L mod 5. The comparison with issue #14006 says that the two results are not comparable. The note on constants that are not explicit is extended, and the table of count ratios is marked as information. The claims did not change. Checker rerun, all claims pass.
