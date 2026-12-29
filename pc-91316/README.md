# The four-dimensional SIC measurement reveals at most 0.56706774 bits

**Answer to the question: yes.** Every unit vector satisfies H(psi) >= 2.3795273174 nats. The proof is computer-assisted and rigorous.
It also gives the exact set of minimizers and a stability bound.

## Claims

1. (Exact arithmetic.) The 16 vectors form a SIC with 96 monomial symmetries. These reduce the state space to a box in R^6. Two of the symmetries satisfy AB = iBA and generate all 16 outcomes, so W = ln 16 - H_min.
2. (Local lemma.) Within trace distance 0.012 of a minimizer phi, H >= H_min + 0.07 T(psi,phi)^2.
3. (Cover.) A certificate with 729,268 cells covers the reduced box. Each of the 718,624 bound cells satisfies H > 2.379527317432 + T^2/20. The other cells are inside the local balls (4,586) or outside the domain (6,058).
4. (Value.) H_min is in [2.3795273174310818072234514437266795, 2.3795273174310818072234514437266796] nats. W is in [0.3930614048086994304454770421060267, 0.3930614048086994304454770421060268] nats, about 0.56706774 bits.
5. (Minimizers and stability.) The minimum is attained at exactly 48 rays, which form one orbit of the symmetries. Each is fixed by an antiunitary symmetry. For every state, H(psi) >= H_min + T(psi)^2/20, where T(psi) is the trace distance to the nearest of the 48 states.
6. (Limit of the constant.) An explicit state shows that 1/20 cannot be replaced by 0.0617.

## Reproduce

`python3 -I verify.py` runs in about 35 seconds on one core and exits 0 only if everything passes. It needs numpy and mpmath. The option `--jobs 8` splits the same work over 8 processes.
The program reads `certificate.npz` (bisection tree and one multiplier per bound cell) and checks every cell with outward rounding. It rejects certificate data of a wrong type or range, and it does not repeat the search. Its output is in `check_output.txt`.

- `proof.md`: full proof.
- `src/search.py`: search that wrote the certificate (`python3 -I src/search.py certificate.npz 0.05 80 0.012`, about 20 seconds). Not needed for the check.
- `src/polish.py`, `src/witness.py`: searches for the approximate minimizer and for the state of Claim 6.
- `src/test_lemmas.py`: random tests with separate code. Logs are in `runs/`.

## Closest earlier result

M. Dall'Arno, F. Buscemi and M. Ozawa (arXiv:1402.0602, concluding section) found the minimum of about 3.433 bits numerically for the 16 covariant SICs in dimension 4, with more than 1000 starting states and no proof. They write: "in dimension d >= 4 it is not clear whether the upper bounds in Theorem 2 are tight or not". That sentence is about the general bound ln(2d/(d+1)). In dimension 4 the problem statement already shows that this bound is not reached. The question about the exact value, and its threshold, come from the problem statement (proposal 12129 by Huai-Ming Yu), which gives 0.3930614048 <= W < ln(8/5). In the sources we read, the minimum is known with proof only in dimensions 2, 3 (covariant SICs) and 8 (Hoggar SIC).
New here: the proof of global minimality, the value to 34 decimals, the exact list of minimizers, and the stability bound. Interval branch and bound over pure states is not new as a method (arXiv:2611.00599 uses it in dimension 3 for another quantity). The bound that also works at the minimizers (Lemmas 5 and 6) was not seen in the sources we read.

## What stays open

- No closed form of H_min is given. The best constant in the stability bound lies between 0.05 and 0.0617.
- The theorem is for the SIC of the question and all its unitary and antiunitary images. With the published count of 16 covariant SICs (Appleby, arXiv:quant-ph/0412001) it covers all of them. A preprint of X. Li (Zenodo 25644914) claims that every SIC in dimension 4 is equivalent to this one. That claim was not checked here.
- A 2015 thesis by A. Szymusiak on this topic is not openly available and was not read. There is only indirect evidence that it has no proof in dimension 4. Seminar slides of the author from 19 October 2015 mention only "preliminary numerical calculations in dimensions 4 to 6", and later papers by the same author list the solved cases without dimension 4.

## The proposer's own solution

The proposer (hmyuuu) published a full solution with the same main answer in their own repository: https://github.com/hmyuuu/OP/tree/909837534de4d946543c57dd95e68f827d298a53/problems/staged-op-0063-4d-sic-informational-power (public since 28 December 2026, 20:24 UTC). We read it on 29 December 2026, for this comparison only. This work was finished before it was public (log entry of 28 December, 14:44 UTC) and does not use it. New beyond it: the stability bound with the trace distance and the limit on its constant.
