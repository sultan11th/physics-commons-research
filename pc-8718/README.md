# PC-8718: isotropic boxes cannot be distilled in the quantum range

**Result.** For every v in [1/2, 1/sqrt2], every finite number n of copies of the isotropic box P_v, and every adaptive wiring with shared randomness, the output box has CHSH score S <= 4v. One copy attains 4v. So the answer to the question is no. With Theorem 10 of Beigi and Gohari (arXiv:1409.3665) for v >= 1/sqrt2, the bound holds on all of [1/2,1].

**Idea.** Hypercontractivity (Bonami, Beckner) and reverse hypercontractivity (Borell) both survive every wiring of any number of boxes, also when the two parties use the boxes in different orders. They bound each output correlation by a function of the two output biases. The number of copies drops out, and a maximum over four real numbers remains. That maximum is 4v.

## Claims

1. Both inequalities are preserved by every deterministic wiring of n copies of P_v (proof.md, Lemmas 1 to 3). `verify.py` tests this on random wirings with unequal orders.
2. Edge lemma: for v in [0.5,0.51] a box near a local edge that satisfies the inequalities has S <= 2 (Lemma 4, interval check plus a proof for the tail).
3. If all four output biases are at most 0.08, then S <= 4v for v in [0.5,0.7072] (Lemma 5, interval power series).
4. In the remaining region S <= 4v, on 907 cells that cover v in [0.5,0.7072] (Lemmas 6 and 7, interval arithmetic with listed test functions).
5. Theorem: S <= 4v for all v in [1/2,1/sqrt2] and all n. The regions of claims 2 to 4 cover everything.

## Reproduce

`python3 -I verify.py` from this folder. It needs numpy and `certificate.npz`, runs in about one minute on one core, and exits 0 only if all claims pass and all four negative controls fail as they should. `python3 -I verify.py 5` uses five processes. The output is in `check_output.txt`. In the line for claim 5, the gap that is 0 up to rounding comes from sampled wirings with one constant output. There the bound 1-|m-n| from positivity is attained, so no positive gap is possible. The line also gives the smallest gap over all other samples.

The certificate lists test functions only. The check evaluates them and does not repeat the search. To rebuild it: `python3 -I src/near_search.py runs/near.npz`, then `python3 -I src/build_middle.py runs/near.npz certificate.npz`. `src/independent_check.py SEED` compares the bounds with 40-digit arithmetic at random points.

## The question is stated as open in the literature

- Beigi and Gohari, arXiv:1409.3665, Section 8 (their eta is our v, formulas in plain text): "We leave the study of this conjecture for the range of parameters eta_1, eta_2 in [1/2, 1/sqrt2], and investigating the success of the above approaches for future works."
- arXiv:2310.16386, before Theorem 3: "A well-known conjecture, regarding distillability of isotropic correlations is that from arbitrary many copies of PR_eta1 it is not possible to distill PR_eta2, where 1/2 < eta1 < eta2 < 1". It adds that the conjecture has been proved for 1/sqrt2 < eta1 < eta2 < 1.
- Brassard, Salwey and Wolf (ITW 2015): "A complementary impossibility theorem for the quantum region is still due."
- The statement is Conjecture 1 of M. Forster's thesis (ETH Zurich, 2012).

## What is known and what is new in the method

The two inequalities for a single box are known (arXiv:1108.1210, equation (1.2), and arXiv:2211.01788, Theorem 8.3.3). Their relative entropy forms are of a known type too (arXiv:2211.01788, Theorem 10.2.2, which credits Kamath and Beigi with Nair for the reverse case). Forward monotonicity under wirings is Theorem 3 of arXiv:1409.3665. New here are the monotonicity of the reverse inequality under adaptive wirings (Lemmas 1 and 3), the reduction to four biases, and the certified bound 4v.

## Closest earlier results

- Beigi and Gohari, arXiv:1409.3665, Theorem 10: all n with shared randomness, only for v >= 1/sqrt2. Section 8 leaves [1/2,1/sqrt2] for future work. New here: the whole range below 1/sqrt2, and the use of the reverse inequality.
- Issue #4320: S <= 4v for all v in [1/2,1], but only for n <= 11. New here: every n.
- Dukaric and Wolf, arXiv:0808.3317, Theorem 2: a cap for all n in the quantum range that is strictly above 4v inside the interval.
- arXiv:1105.2513 and arXiv:1108.0537 claimed the statement in 2011. Their author withdrew both, the first because of an error in Lemma 2 and the second because it depends on the first. Nothing here relies on them.

## Limits and what stays open

- The proof is computer assisted. The interval bounds are double precision numbers widened after each operation, not directed rounding. They assume that the numpy functions exp, log, sin and cos have the accuracy stated in proof.md, Section 9. `src/library_accuracy.py` tests this on samples.
- The two-point inequalities of Bonami-Beckner and Borell are cited, not proved here.
- Distillation of boxes that are not isotropic is not addressed. A short proof without a computer is open.
