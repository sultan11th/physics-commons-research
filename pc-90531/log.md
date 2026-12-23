# Log

## 2026-12-23 07:42 UTC
- Read the problem, its proposal thread and the earlier accepted result. The full question is open according to arXiv:2208.07386v4, Table 2.
- Two web searches found no newer answer.
- Ladder models: derived a one-copy NH formula by hand and compared it with a grid estimate of the MI value. Weights (1,2,6) show a gap (23 against about 22.80).
- SU(3) generator models: a first formula suggested a gap for the adjoint representation. It violated the block symmetry. The corrected linear program shows no gap for dimensions 3, 6, 8 and 27. Dead end for counterexamples.
- Decision: attempt a counterexample with an anisotropic multiplier, with ladder models at all copy numbers as the fallback.

## 2026-12-23 07:45 UTC
- Prior-work search finished. No public proof or counterexample found for MI-NH persistence at full rank.
- One-copy ladder gaps and an attainability criterion are already public (Zenodo 23489570, issue #4722). A ladder result would need even copy numbers without a flag to be new.
- The persistence argument with a flag already covers all two-parameter models with the symmetries of issue #4722.
- One cited paper (arXiv:2609.35975) could not be opened because a PDF tool is missing.

## 2026-12-23 07:50 UTC
- Public issue search: only #4722 names the problem. Proposal thread #3778 unchanged in substance.
- Exactness criterion derived: if commuting X1, X2 and antisymmetric N solve T1 = R.X1 + [N,X2]/2, T2 = R.X2 - [N,X1]/2 with [[R,N],[-N,R]] >= 0, then a projective measurement attains NH in that sector.
- This holds near every one-parameter (rank-one) multiplier with simple score spectrum. Route: flagged sum of a qubit B (pins the one-copy multiplier in the gap region of A) and a small weight of a gap model A. At two copies the multiplier moves close to rank one, where nothing has a gap.
- Random search, real two-parameter models: no gap in 300 qutrit samples, gaps up to 2 percent in 15 of 120 four-level samples.

## 2026-12-23 07:55 UTC
- Main target reached numerically. Model: 0.99 (qubit B) + 0.01 (four-level A), direct sum, dimension six. One copy: MI lower bound exceeds the NH value by about 1.4e-3. Two copies: all swap sectors satisfy the exactness criterion with margin about 0.6.
- Larger weight on A or larger second cost destroys one side or the other (scan of 60 parameter choices).
- Next: exact certificates (rational for one copy, interval Newton for two copies).

## 2026-12-23 07:57 UTC
- Certificates written and checked. One-copy gap at least 0.0012621 in exact fractions. Two-copy system with 1021 unknowns has a proved exact solution, and the dual inequality is strict.
- Cross-check on the full 36-dimensional space: the projective measurement has cost 0.41273857, equal to the NH value found by a separate maximisation up to 5e-9.
- Public issue search repeated (halfway and final): only #4722, no new comments in #3778. Two fresh web searches found no faithful two-copy closure of the MI-NH gap.
- Verdict: candidate, full solution (negative answer).

## 2026-12-23 08:05 UTC
- Revision after an independent report. It found no error in the proof or the numbers, only small points.
- Corrected the stated run time in the checker. Said that Lemma 4 is a standard optimality argument. Added that the Holevo and SLD bounds coincide for this real model, with values. Stated the relative size of the one-copy gap.
- Added a stress test (claim 4 with rounding allowances 1000 times larger) and a certified nearby model that is irreducible, which supports claim 5 and shows that a direct sum is not needed.
- Reran the checker: all claims pass. Public issue search repeated: only #4722 names the problem.
