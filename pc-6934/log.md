# Log (UTC)

- 2026-12-25 22:40. Read the problem entry. No earlier issue or accepted result is listed.
- 2026-12-25 22:41 to 22:44. Read the posing paper and the contractivity paper. Derived a bound for rank-one jump operators by hand.
- 2026-12-25 22:44. First numerical scan of the key lemma crashed (underflow of state weights). Weights were capped.
- 2026-12-25 22:45. Scan repeated. The lemma holds with constant 1 for rank-one operators. It fails at a single time for higher rank (dead end for a direct extension).
- 2026-12-25 22:45. 1200 random drives with a rank-one operator: the ratio of Q2 to the mean photon number stays below 0.96. The pi-level control grows with T.
- 2026-12-25 22:47. Time-window version of the lemma tested on seven structures. Only the pi-level structure grows without saturation.
- 2026-12-25 22:48. Literature searches done. The journal version repeats the open statement.
- 2026-12-25 22:48. Checked the proof steps on random instances. A finite-difference mismatch was traced to step size. The identity holds to 9e-15.
- 2026-12-25 22:50. Decision: attempt. The rank-one bound is proved on paper. The general classification is still a conjecture in one direction.
- 2026-12-26 02:18. Prior-work search finished (started 02:15). No public proof of the rank-one bound or of the full classification was found. The quadratic
  mechanism for two blocks and the contractive case are already public. Three deleted Zenodo records could not be read.

- 2026-12-26 07:02. Working session. The rank-one proof was re-derived line by line and holds. The conjectured classification (superlinear if and only if two
  orthogonal invariant blocks with non-collinear amplitudes exist) was found to be false in one direction. A four-level operator without such blocks gives numerically T^{3/2}.
- 2026-12-26 07:02. Proofs found on paper: quadratic growth if and only if the block condition holds, growth T^{2-1/k} for chain operators, linear bound for Hermitian
  operators, and a complete answer for at most three levels without final projection. Dead ends: a general criterion for four or more levels through almost orthogonal
  cyclic subspaces (the step from almost invariant to sustainable pairs resisted), and the three-level bound with final projection (a logarithm is lost).
- 2026-12-26 07:22. The dead end with final projection is resolved. The projector commutes with the interferometer generator, so the projected QFI is at most the
  unprojected QFI divided by the success probability. All linear upper bounds need only the case without projection.
- 2026-12-26 07:29. One non-radiating level plus a radiating block on four levels: a pulsed drive beats linear growth although the block condition fails. Numerics confirm (T/log T)^(4/3).
  For three radiating levels the growth is linear.
- 2026-12-26 07:36. The checks of claims 3 and 6 had failed because exact zero tests compared Gaussian rationals with the integer 0. Fixed. All six claims pass.
- 2026-12-26 07:44. The result for one non-radiating level was sharpened to the exact exponent 2-2/(n-1) for every n, with matching upper and lower bounds up to a logarithm.
  The loss per burst was computed for n = 3 to 6 and tends to m^(n-1)/(n-1)!.
- 2026-12-26 07:48. Public issue search: no issue on this problem. Four more web searches: nothing on the claims.
- 2026-12-26 07:53. The bound o(T^2) without the block condition was improved to T^(2-eta) with eta(L) > 0, through a loss identity over jump records and the Lojasiewicz inequality.
- 2026-12-26 07:53. Dead ends: the exact exponent for several non-radiating levels (the energy argument needs one conserved quantity, and the replacement by the loss identity
  loses a logarithm or needs too many jumps), and a general criterion for four or more levels.
- 2026-12-26 08:21. A referee report was received. Main objection: the lower bound of claim 6 was proved only for the joint state with the emitters kept.
- 2026-12-26 08:22. Public issue search: no issue on this problem.
- 2026-12-26 08:22 to 08:24. The objection is resolved by a proof. Projection of both emitters on (chi+u)/sqrt 2 after the last cycle gives the same lower bound, with pair success probability tending to 1/4.
  A direct computation of the projected QFI for blocks on 3, 4 and 5 levels agrees with the joint QFI to three digits or more (`runs/projected.txt`).
  The projected and the joint QFI now have separate symbols. Claim 3 states both versions, claims 2 and 5 state the range of p0. The open statement was confirmed again in the text of the journal version.
- 2026-12-26 08:24 to 08:27. The checker got optimised drives for claim 5. A first version of this search failed its negative control (it missed the known quadratic growth), so it was too weak to support anything.
  A stronger search finds the control. The saved runs (`runs/drive_search.txt`) reach QFI/T = 68.5 for family II and 13.2 for family I. QFI/T changes by less than 2 percent from T = 640 to T = 40960 there.
  An exploratory run with another optimiser, not saved, found a larger value of about 20.1 for family I. So these numbers are not optimal values.
- 2026-12-26 08:27. The test called "stays bounded below" was replaced. Its ratios fall over the whole range. They are now only reported.
- 2026-12-26 08:27 to 08:29. Full run of the checker: all six claims pass, exit code 0, 80 seconds. README, result file and source list updated.
- 2026-12-26 08:30. Public issue search: no issue on this problem. The times of the revision entries above were first written as estimates. They were corrected here from the file and clock times.
- 2026-12-26 08:41. A second referee report was received. It found no fatal problem and listed four minor ones.
- 2026-12-26 08:43 to 08:46. All four are addressed.
  Theorem 3, photon number: the cross term between the two branches is now computed. It is 0 for k >= 3 and at most eps^2/2 for k = 2, below the slack h^2, at every time.
  Wording: every statement of the exponent of claim 6 now says one non-radiating level, generic radiating block, up to a logarithm. The title now quotes the explicit operators of claim 3.
  Theorem 3 at moderate T: direct values for k = 2 and 3, for k = 2 also with projection (`runs/chain_moderate_T.txt`).
  Constant of claim 1: a search over drives finds at most QFI/n = 17.6 against the proved 162.51 (`runs/rank_one_search.txt`), so the constant is not sharp and the final inequality is a weak test.
  The checker now also tests the identity for Q2, the energy balance and each intermediate integral of the proof, with a rank two control that breaks the bound.
- 2026-12-26 08:48. Full run of the checker started at 08:47: exit code 0, 96 seconds. Public issue search: no issue on this problem.
