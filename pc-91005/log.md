- Sat Dec 26 18:44:56 UTC 2026 read inputs, no earlier solution, fetch cited note
- Sat Dec 26 18:49:30 UTC 2026 symmetric random search n=8,9,10,12 (45 s each): best minima equal the two-contact family, none above 1/3. Next: annealing with masses held in (1/3,1)
- Sat Dec 26 18:50:46 UTC 2026 annealing attracted to near-equal masses (residual 4.2e-4 = one weak reflection), add at-least-two-contacts condition
- Sat Dec 26 18:52:02 UTC 2026 annealing now drawn to the two-contact family near 0.327, raise mass floor to 0.38 and list every distinct solution
- Sat Dec 26 18:53:16 UTC 2026 many new solutions with extra contacts at n=10..18, all minima below 1/3. Next: trend of best minimum among solutions with first mass above 1/3
- Sat Dec 26 18:55:30 UTC 2026 best minimum with first mass above 1/3: .1615 (n=8) .2041 (10) .2186 (12) .2249 (14) .2306 (17). Next: evolutionary growth in n from these
- Sat Dec 26 18:56:37 UTC 2026 evolutionary round 1: .2447 (n=16) .2484 (n=14) .2506 (n=19) .2608 (n=24), no hit above 1/3. Start four merged rounds
- Sat Dec 26 18:57:25 UTC 2026 reduced to a local problem: symmetric defect in a uniform bulk M>1/2 that maps (fast ahead) to (fast behind)
- Sat Dec 26 18:58:40 UTC 2026 local defect search best .2408, below the full-chain search (.2605 n=16, .2748 n=20, .2778 n=29). Continue full-chain search from merged pool
- Sat Dec 26 18:59:42 UTC 2026 merged round: .2885 (n=20) .2971 (n=26). Continue with tournament selection
- Sat Dec 26 19:01:35 UTC 2026 best minimum now .3159 (n=35), .3143 (n=33), .3051 (n=29). Extend to n up to 50
- Sat Dec 26 19:03:45 UTC 2026 best minimum .3271 (n=37). Write timing check, continue
- Sat Dec 26 19:04:46 UTC 2026 .3271 (n=37), .3247 (n=39), .3243 (n=36) verified: positive gaps from a linear program, 60-digit event simulation gives final velocities to 1e-58. .3306 (n=41) has zero timing margin, not counted
- Sat Dec 26 19:06:54 UTC 2026 velocity solutions above 1/3 found: .33505 (n=39), .33368 (n=35), .33366 (n=33), .33358 (n=37). All fail the timing program (zero margin). Filter pool by realizability
- Sat Dec 26 19:07:04 UTC 2026 realizable solution .33098 (n=41). Failures come from the central joining, not the prefix. Short rounds with realizable parents only
- Sat Dec 26 19:10:06 UTC 2026 counterexample candidate: n=43, 107 contacts, min intermediate mass .3337045834 above 1/3, positive gaps, 60-digit simulation reaches (0,..,0,1). Next: interval proof
- Sat Dec 26 19:10:39 UTC 2026 interval certificate passes for n=43. Two web searches and four cited abstracts: no earlier answer found
- Sat Dec 26 19:11:33 UTC 2026 n=41 example also certified (min .3336551125). First control was a no-op edit, replaced by ten controls per example, all altered inputs rejected. The plan is written
- Sat Dec 26 19:20:02 UTC 2026 prior-work search finished. Papers, citing papers, public issues, theses, GitHub and Zenodo searched. No earlier example above 1/3 found. Closest is the proposers' note, Section 10. The Hwang thesis (UMass Boston 2016) could not be opened (HTTP 403)
- Sat Dec 26 20:04:51 UTC 2026 session start. Public issue search: no solution posted
- Sat Dec 26 20:10:00 UTC 2026 (about) second checker written with integer interval arithmetic, shares no code with the first. Both first examples (n=41, n=43) pass
- Sat Dec 26 20:15:00 UTC 2026 (about) window and beam searches: velocity-only solutions with least mass up to .3410 (n=50), all without positive gaps. Tracking positions in the beam removes them. Dead end for K up to 6 moving particles
- Sat Dec 26 20:25:00 UTC 2026 (about) found the mechanism: groups of light particles let the following pulse absorb the small velocities left by the leading pulse. Gadgets that change the speed difference only partly were searched (up to 8 new masses) and not found
- Sat Dec 26 20:31:00 UTC 2026 new search that computes the launcher exactly and evolves only the centre: least mass .33420 (n=55) in the first round
- Sat Dec 26 20:39:00 UTC 2026 least mass .3343050767 (n=79) with the timing test inside the search
- Sat Dec 26 20:47:00 UTC 2026 short chains: n=40 (.33368), then n=37 (.33334). Longer runs with n at most 37 give nothing shorter
- Sat Dec 26 20:52:00 UTC 2026 (about) the first checker was inconclusive for n=79 because its position intervals grew too wide with a mass box of 1e-45. Masses are now stored with 85 digits and the box is 1e-70. Both checkers accept n=37 and n=79 with narrow enclosures
- Sat Dec 26 20:55:24 UTC 2026 deliverables written. Prior-work search repeated (issues, citing papers, web, theses, repositories, general form): no earlier example above 1/3. The proposal was accepted as PC-91005, no solution is posted there
- Sat Dec 26 20:58:21 UTC 2026 search stopped, raw results saved in runs/. Final run of the checker
- Sat Dec 26 21:01:52 UTC 2026 public issue search: one partial result is now posted on PC-91005 (issue 9758, exclusion up to eleven particles). It leaves arbitrary numbers of particles open and is compatible with the examples here. Comparison added to all deliverables. The public problem index does not list PC-91005 yet, so the statement in issue 8994 is the one used
- Sat Dec 26 21:02:01 UTC 2026 last public issue search and thread of issue 8994 read again: nothing beyond issue 9758. Checker passes all 6 claims. Deliverables final
- Sat Dec 26 21:19:43 UTC 2026 report of a separate reviewer received: no fatal problem, eight minor points. Changes made for them:
  1. Form of the masses: proof added that they are algebraic numbers, and the exact meaning of the certified box is stated. A PSLQ search found no small polynomial for m_1 (degree up to 20, coefficients up to 10^12). An explicit minimal polynomial is not given, and this is listed as open. A first PSLQ run had a tolerance that was too loose and returned false relations. It was rerun with a strict tolerance and a known control
  2. The problem number PC-91005 is now in the headings and in result.json
  3. Claims 1, 2 and 3 have separate tests with separate results, and every control must fail at the expected test
  4. The decimal simulation covers even n and has no speed cutoff. A new record with even n = 40 (41 particles, least mass above .33367) is added, and the three-particle chain is simulated too
  5. The example with 80 particles and the wider margin is now stated in the headline next to the one with 38 particles, with all margins
  6. builds_on names issue 8994
  7. Issue 9758 stays marked as not checked and not used
  8. Public issue search repeated: only issue 9758, no full answer. The search has to be repeated at release
- Sat Dec 26 21:19:43 UTC 2026 checker rerun: all 6 claims pass. The separate mpmath check accepts all three records
