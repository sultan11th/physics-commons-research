# Log (UTC)

The work was done in three long sessions on 30 and 31 December 2026 (UTC). The first two proved weaker versions, and each session started from the proof of the one before. The logs are `trace_first_session.md`, `trace_second_session.md` and `trace/session.md`.

- 2026-12-30T22:47Z Start. Public issue search: nothing on this statement. Prior-work search in Zenodo, Hexagon and the web: no proof of equal tensions for plain loops of a nonzero class.
- 2026-12-30T22:50Z to 23:20Z (approximate) Route chosen: plain loops against static energies by reflection positivity, with density of words as the key point. First numerical test used a power iteration that had not converged and gave an impossible order of two energies. Repeated with a Lanczos method: E(2a) <= V(2a) <= 2E(a) in all 12 cases.
- 2026-12-30T22:50Z to 23:20Z (approximate) Dead end: the elimination of links fails at the site behind the charge, because the Gauss law mixes in the charge matrix. Repaired by a derivative identity and the relation (14) of proof.md. On finite tori the words are not dense, because the winding flux is conserved. So Theorem 2 is stated for slices free in one direction and for infinite tori.
- 2026-12-30T23:06Z to 23:25Z verify.py assembled, all claims pass, all controls fail as they should.
- 2026-12-30T23:25Z to 23:37Z Proof written in full. The derivative argument at the site behind the charge was rewritten without unbounded operators.
- 2026-12-30T23:37Z to 23:40Z Extra rank tests for the abelian groups Z3 and Z7: the words fill the space in all coupled cases, and 7 of 49 dimensions without coupling.
- 2026-12-30T23:40Z Second public issue search and final prior-work search (Zenodo, Hexagon, web, citing papers, theses): nothing with the same statement. Related records added to sources.md.
- 2026-12-30T23:40Z Final run of verify.py saved, deliverables complete.
- 2026-12-30T23:55Z Report of an independent reader received: no fatal problem, five points of text to fix, and a list of parts that the reader did not recompute.
- 2026-12-30T23:56Z Kanazawa, arXiv:0808.3442, Theorem 2, the remarks after it and the closing note read again. Theorem 4(a) is now marked as known in substance, with (b) as the new part (README, proof.md Sections 1 and 11, result.json). The same paper reports a strong coupling equality of Münster, which is now mentioned too.
- 2026-12-30T23:56Z Eriksson's reflection step for class zero is credited, and the caveat on Borgs and Seiler (abstract only) is stated in README and result.json. Another web search for the full text found only bibliographic pages. Dependence of the limit energies on the ultrafilter stated in Section 7. Requirements of the program stated in README.
- 2026-12-30T23:56Z Parts not recomputed by the reader read again: Lemmas 4 and 5, Theorem 1(b), Section 11(b), Proposition 1, the static part of Proposition 2, and the interval code for Lemma 3 (directions of all comparisons, tail bound). No error found. One sentence added in Section 11(b): the segment energies for c and -c are equal. No theorem was changed.
- 2026-12-30T23:57Z Public issue search repeated, no new post on this statement. verify.py run again, exit code 0, all six claims pass, output identical to the saved one. Deliverables updated.
