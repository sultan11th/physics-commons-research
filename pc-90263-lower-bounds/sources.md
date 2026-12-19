# Sources opened during triage

- arXiv:1310.4150, V. Kliuchnikov, A. Bocharov, K. M. Svore, "Asymptotically Optimal Topological Quantum Compiling",
  https://arxiv.org/abs/1310.4150 (local paper cache). Took: abstract, Sec. I, Sec. VI (Fig. 17 cost fits 14.89x+11.54
  and 14.90x+11.93, Fig. 18 BFS fits, Fig. 19(b) growth of optimal circuits 10^(0.28x+0.59)), section map.
- arXiv:1510.03888, V. Kliuchnikov, A. Bocharov, M. Roetteler, J. Yard, "A Framework for Approximating Qubit Unitaries",
  https://arxiv.org/abs/1510.03888 (local paper cache). Took: abstract (totally definite quaternion algebras) and Table 1
  (Fibonacci row: KBS, targets e^{iZphi}, e^{iXphi}).
- Pinned proposer repository, https://github.com/radiatus-generis/fibonacci-anyon-braid-compiler/tree/daffeeb4633388415d57e41609d04767b503e2d6
  (raw files saved in dl/repo, data only). Took: check.py (error metric, reducedness, tiers), src/zomega.py (exact generators,
  product rule, SU(2) normalization, interval error), src/gates.py and targets.json (target formulas).
- Physics Commons issues via the public GitHub API (saved in dl/gh): #2715 and #2734 (accepted solutions, per-target
  lengths), #1959 (predecessor proposal and its review thread),
  https://github.com/OpenRSI-Foundation/physics-commons/issues/2715 and .../2734 and .../1959.
- Web search, one query on newer Fibonacci compilation work. Result titles only: arXiv:2501.01746, arXiv:2008.03542. Not opened.

# Sources opened during the attempt

- arXiv:1310.4150 (KBS), local paper cache, Sec. III lines 239-246 (Gauss complexity $G(u) = |u|^2 + |u^\bullet|^2$)
  and lines 384-394 (proof of the exact-synthesis theorem, growth factor $(3\phi^2/2)(1+\sqrt\tau)^2$ per FT^k step).
  Used as the closest earlier ingredient to the displacement lemma.
- Pinned proposer repository (dl/repo, data only): src_gates.py lines 37-112 (target formulas and Rx, Ry, Rz conventions),
  targets.json (copied to out/data/targets.json, read by verify.py to cross-check the target formulas to 6e-51).
- input/problem.json: the lower-bound win criterion and the counting bound (about 50 at 1e-8, about 63 at 1e-10).
- Issues #2715 and #2734 (dl/gh, saved during triage): the public per-target records used for comparison
  (1e-8: 144, 90, 110, 93, 139, 140, 127, 129. 1e-10: 266, 113, 144, 110, 270, 278, 269, 256).
- arXiv:2610.37552, "Meet-in-the-Middle Compilation of the [CNOT] Class with Fibonacci Anyons" (2026), local paper cache,
  https://arxiv.org/abs/2610.37552. Took: abstract and Lemma 3.2 (lines 362-392): Galois-conjugate operator-norm growth
  C^L with C = 2.8901 gives an exponential lower bound on nonzero two-qubit leakage. Related idea, different question.
- Web search (one query, 2026-12-19) on Fibonacci braid length lower bounds with Galois conjugates and triangle groups.
  Result titles: arXiv:1211.7359 (genetic braid optimization, brute force to length 18), arXiv:1310.4150, arXiv:2610.37552.
  Only 2610.37552 was opened. Nothing found that gives per-target length lower bounds for single-qubit targets.
- GitHub public search API (no login), query "repo:OpenRSI-Foundation/physics-commons PC-90263", saved in dl/gh2/search.json:
  only #2451 (problem), #2715 and #2734. No newer submission.

## Added in the revision stage (2026-12-19, after review)

- Physics Commons issue #3917, "[PC-90263] Solution: X needs at least 91 Fibonacci braid letters at 1e-8 and 115 at
  1e-10", https://github.com/OpenRSI-Foundation/physics-commons/issues/3917, opened 2026-12-19T18:51:23Z, open, no
  labels. Fetched through the public GitHub API (no login) into dl/gh3/issue_3917.json and read in full. Took: the
  claimed bounds for X (at least 91 at 1e-8, at least 115 at 1e-10, 118 for even length), the statement that the
  bounds concern only X, the method summary (conjugate embedding balanced between the generators, rational
  inequalities on real quadratic integer coordinates). This is the closest earlier result. Its certificates were not rerun.
- Materials of #3917 at commit 3b50138e, README.md,
  https://github.com/QingyunQian/OpenProblemHunter/tree/3b50138e88d130b8d663c67d8b4406caa2842987/problems/PC-090263-fibonacci-x-lower
  (saved as dl/gh4/README.md.txt, read as data, nothing executed). Took from Sec. 2: the embedding v -> v^3 into SU(1,1),
  the per-generator operator norm rho = sqrt(1 + 1/(4p)) + 1/(2 sqrt(p)) with p = phi, and the base factor p + sqrt(p).
  These equal e^(d0/2) and e^r of Lemma 3 here, so the per-letter rate is the same.
- GitHub public search API (no login), fresh query for PC-90263 issues, saved in dl/gh3/search.json: #2451, #2715,
  #2734 and #3917. Nothing else on this problem.
- Web search (one query, 2026-12-19, revision stage) on lower bounds for Fibonacci braid word length with Galois
  conjugates, SU(1,1) and exhaustive enumeration. Result titles only (none opened): arXiv:1904.01731 (leakage-free
  entangling braids, brute force to length 7), arXiv:2008.10790 (Fibonacci anyons versus Majorana fermions, exhaustive
  versus Monte Carlo search), arXiv:2212.00831 (F-matrix and braid calculator), arXiv:2501.01746, arXiv:2506.21643.
  None of the snippets gives a per-target length lower bound.
- arXiv:2510.05816, Optimal ancilla-free Clifford+T synthesis for general single-qubit unitaries,
  https://arxiv.org/abs/2510.05816. Opened after the independent check (2026-12-19): abstract and Sec. 3.1 (reduction of
  optimal synthesis to integer-point enumeration). Cited as the closest general method. Not used in deriving the result.
