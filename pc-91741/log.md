# Log (UTC)

- 2027-01-02 06:05 Start. Public issue search: no submission on this problem. Read the plan and the proof of Gács.
- 2027-01-02 06:09 The planned route used a non-linear size function on the cone around a special vertex and needed a splitting lemma. Replaced by the 3-fold branched cover, where the three linear functions exist at the special vertices too.
- 2027-01-02 06:10 First version of verify.py. All identities held. Claim 2 reported FAIL because the sample at n = 4 had too few graphs of the wanted kind. Roots near special vertices and more noise were added.
- 2027-01-02 06:11 Second run: the same coverage condition failed at n = 12. More histories were sampled there. The condition itself was not changed.
- 2027-01-02 06:12 Web searches, citing papers and public issue search: nothing on a sphere or a cone point. Closest general lemmas noted and cited.
- 2027-01-02 06:13 All claims pass. Separate simulation in src/simulate.py for n = 6, 12, 24 (illustration).
- 2027-01-02 06:15 proof.md written and revised. Last public issue search and web search: no change.
- 2027-01-02 06:26 Revision after the report. Claim type changed to partial result (part (a) in full, part (b) open). Lemma numbers in verify.py aligned with proof.md. Claim 2 now prints one entry for each n, with the same tests and thresholds. Commit of FTQCLean confirmed and given in full. README quotes the open statement of the problem, names the covering argument of Gács, and compares p_0 with simulations. Checker rerun, all claims and the control pass. Public issue search: no change.
