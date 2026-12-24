# Upper bounds for the 3D Coulomb gap (partial result)

**The question (quadratic law or not at strong disorder) is not settled here.** Two upper bounds are proved. The first one is for the model exactly as stated.

## Results

N(eps, W) is the limsup over L of the integrated single-particle density of states of the true ground state.

**Theorem A (the stated model, uniform disorder on [-W, W]).** There are absolute constants c, C, W0 such that for all W >= W0 and 0 < eps <= 1

    N(eps, W) <= C W^(1/2) eps ( eps^(1/7) + exp(-c W^(3/2)) ).

So the power law N <= C' W^(1/2) eps^(8/7) holds for all energies down to an exponentially small scale, eps >= exp(-7 c W^(3/2)). Below that scale a linear term may remain, with a coefficient that is exponentially small in W^(3/2). The bound known before is 2 eps/W for the limsup over L (4 eps/W for every L). The new bound is smaller for all W above an absolute constant and all eps below a threshold that depends on W.

**Theorem B (a variant with smooth disorder).** If the on-site energies have a density with finite Fisher information and finite fourth moment, for example any centred Gaussian, then N(eps) <= C eps^(8/7) for all 0 < eps <= 1, at any disorder strength.

All constants are qualitative. They are not computed.

## What stays open

- The question itself. No milestone of the stated model is fully reached. The first one asks for an exponent above 1 as eps -> 0. Theorem A gives it only down to the exponentially small scale, because sites with on-site energy within distance 1 of +-W leave a linear term.
- The exponent 3, any lower bound, and the choice between the quadratic law and depletion, for every disorder law.

## Closest earlier results

The linear bound N_L <= 8 eps sup(rho) for a general density rho, written out in the problem proposal (issue #5756, where it reads 4 eps/W for the uniform law at every L, and 2 eps/W for the limsup), and the heuristic arguments for exponent 3 or exponential depletion (Davies, Philosophical Magazine B 52 (1985) 511, and Efros, Skinner, Shklovskii, arXiv:1105.1712). The physical arguments suggest much smaller densities of states than the bounds proved here. New here: proofs that go below the linear bound.

## Claims (proofs in `proof.md`, tests in `verify.py`)

1. The averaged response of the ground state to the disorder equals an average with the score rho'/rho, and one wall measure serves all sites that flip together (Section 3).
2. If a site at distance below l is filled when site k empties, the stability event of k costs a second factor of order eps (Lemma 2).
3. The number of flips with no opposite flip within l is at most C times the squared smoothed charge of the flip (Lemma 4).
4. The smoothed potential minus mu is bounded by a local maximum of the disorder plus a constant (Lemma 5).
5. Theorem B: N <= C eps (l^3 eps + l^(-1/2)) + C eps^2, and l = eps^(-2/7) gives the exponent 8/7 (Sections 1 and 6).
6. Theorem A: a cutoff near +-W keeps the argument valid for the uniform law up to walls that flip a site near the edge, and such walls have probability at most C exp(-c W^(3/2)) (Section 7, Lemmas 7 and 8).

Reproduce: `python3 -I verify.py` (needs numpy, about half a minute). It tests each lemma on random instances. It is not a substitute for the proof. Checks 1, 4 and 6 contain negative controls. The exponential bound of Lemma 7 and the asymptotic exponent on large systems are not tested numerically.

Review status: the proof was written by an AI model. Two separate review sessions read it line by line (the first one Sections 1 to 6, the second one all sections) and found no error. It is not formally verified or refereed.
